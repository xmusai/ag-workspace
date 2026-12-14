#!/usr/bin/env python3
"""Rebuild the search indexes of 07-Clients and 08-Companies from the frontmatter.

Run from anywhere:  python3 06-Operations/tools/build_indexes.py [--check]

  --check   write nothing: print the warnings and which CSVs are out of date
            (exit code 1 when any is)

Writes
  08-Companies/index.csv               one line per company, every identifier
  08-Companies/people.csv              one line per person per company
  08-Companies/shared-identifiers.csv  identifiers used by more than one company
  08-Companies/networks.csv            one line per network, with how many companies ended badly
  07-Clients/index.csv                 one line per client
  07-Clients/cases.csv                 one line per case

Prints warnings for missing fields, broken links and misnamed folders, and suggests
companies that share a person and a phone, address, domain or email but are not linked yet.
Checks credit report reviews (score 1-5, lesson ids that exist in quality.md) and prints
a short review summary.
Needs only the Python standard library (3.8+).
"""
import argparse
import csv
import io
import re
import sys
from collections import defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[2]
CLIENTS = ROOT / "07-Clients"
COMPANIES = ROOT / "08-Companies"
QUALITY = ROOT / "04-Delivery" / "credit-reports" / "quality.md"
LESSON_ID = re.compile(r"\bQ-\d{3}\b")
REVIEWED = {"signed-off", "sent", "closed"}
CASE_TYPES = {"research", "credit-report", "kyc-report", "collection"}
CASE_STATUSES = {"draft", "signed-off", "sent", "closed"}
CASE_DIR = re.compile(r"^(\d{4}-\d{2}-\d{2})_([a-z-]+?)_([a-z]{2})-(.+)$")
SEP = " | "
COUNTRY_DIR = re.compile(r"^[a-z]{2}$")
COMPANY_ID = re.compile(r"^[a-z]{2}/[a-z0-9-]+$")
ENDED_BADLY = {"bankrupt", "dissolved", "struck off", "in liquidation"}
LINK_TYPES = {"predecessor", "successor", "parent", "subsidiary", "same person", "same address",
              "same phone", "same domain", "look-alike"}
INVERSE = {"predecessor": "successor", "successor": "predecessor", "parent": "subsidiary",
           "subsidiary": "parent"}
NETWORK_PATTERNS = {"phoenix", "group", "look-alike", "unclear"}
NETWORK_STATUSES = {"suspected", "confirmed"}

warnings = []
CHECK = False
stale = []


def warn(path, msg):
    warnings.append(f"{path.relative_to(ROOT)}: {msg}")


# ---------- frontmatter ----------

COMMENT = re.compile(r"\s{2,}#\s.*$")
PLACEHOLDERS = {"Full Name | role | from YYYY-MM | to YYYY-MM or empty", "Name | role | email | phone", "Full Name"}


def parts(entry, n):
    """Split 'a | b | c' into exactly n stripped parts."""
    return ([p.strip() for p in entry.split("|")] + [""] * n)[:n]


def clean(value):
    value = COMMENT.sub("", value).strip()
    if value.startswith("#"):  # whole value is a comment, e.g. "key:   # hint"
        return ""
    return value


def read_frontmatter(path):
    """Parse the simple frontmatter format described in 08-Companies/README.md."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        warn(path, "no frontmatter")
        return {}
    data, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s+-\s*(.*)$", line)
        if m and key:
            item = clean(m.group(1))
            if not isinstance(data[key], list):
                data[key] = []
            if item and not item.startswith("<") and item not in PLACEHOLDERS:
                data[key].append(item)
            continue
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            key, value = m.group(1), clean(m.group(2))
            data[key] = [] if value == "[]" else value  # "" becomes a list if items follow
            continue
        warn(path, f"unreadable frontmatter line: {line!r}")
    warn(path, "frontmatter not closed with ---")
    return data


def as_list(value):
    if isinstance(value, list):
        return value
    return [value] if value else []


def text(value):
    return SEP.join(as_list(value))


# ---------- normalising identifiers for matching ----------

def strip_until(value):
    """Drop a trailing '(until YYYY-MM)' marker from an old identifier."""
    return re.split(r"\(until", value)[0]


def norm_phone(p):
    digits = re.sub(r"\D", "", strip_until(p))
    return digits[-9:] if len(digits) >= 9 else digits


def norm_domain(d):
    d = d.lower().strip()
    d = re.sub(r"^https?://", "", d)
    d = re.sub(r"^www\.", "", d)
    return d.split("/")[0]


def norm_code(c):
    return re.sub(r"[^A-Z0-9]", "", c.split("(")[0].upper())


def norm_text(t):
    t = strip_until(t)
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


# ---------- companies ----------

def load_companies():
    companies = {}
    for path in sorted(COMPANIES.glob("*/*.md")):
        if not COUNTRY_DIR.match(path.parent.name):
            continue
        fm = read_frontmatter(path)
        expected = f"{path.parent.name}/{path.stem}"
        cid = fm.get("id") or ""
        if cid != expected:
            warn(path, f"id is {cid!r}, should be {expected!r} (the file path)")
        for field in ("name", "country"):
            if not fm.get(field):
                warn(path, f"missing {field}")
        for entry in as_list(fm.get("related")):
            target, link, _ = parts(entry, 3)
            if link not in LINK_TYPES:
                warn(path, f"related {target!r}: link type {link!r} not one of {sorted(LINK_TYPES)}")
        companies[expected] = (path, fm)
    return companies


def load_networks(companies):
    networks = {}
    for path in sorted((COMPANIES / "networks").glob("*.md")):
        fm = read_frontmatter(path)
        nid = path.stem
        if fm.get("id") != nid:
            warn(path, f"id is {fm.get('id')!r}, should be {nid!r} (the file name)")
        if fm.get("pattern") not in NETWORK_PATTERNS:
            warn(path, f"pattern {fm.get('pattern')!r} not one of {sorted(NETWORK_PATTERNS)}")
        if fm.get("status") not in NETWORK_STATUSES:
            warn(path, f"status {fm.get('status')!r} not one of {sorted(NETWORK_STATUSES)}")
        for entry in as_list(fm.get("members")):
            member = parts(entry, 1)[0]
            if COMPANY_ID.match(member):
                if member not in companies:
                    warn(path, f"member {member!r} has no profile")
                elif nid not in as_list(companies[member][1].get("network")):
                    warn(companies[member][0], f"listed in network {nid!r} but its network field does not say so")
        networks[nid] = (path, fm)
    for cid, (path, fm) in companies.items():
        for nid in as_list(fm.get("network")):
            if nid not in networks:
                warn(path, f"network {nid!r} has no file in 08-Companies/networks/")
            elif cid not in [parts(e, 1)[0] for e in as_list(networks[nid][1].get("members"))]:
                warn(path, f"says network {nid!r}, but that network does not list it as a member")
    return networks


# ---------- clients and cases ----------

def load_clients():
    clients = {}
    for folder in sorted(p for p in CLIENTS.iterdir() if p.is_dir()):
        if folder.name == "_template":
            continue
        profile = folder / "CLAUDE.md"
        if folder.name == "_internal":
            clients[folder.name] = (folder, {"name": "AgroCheck (internal)"})
        elif profile.exists():
            fm = read_frontmatter(profile)
            if not fm.get("name"):
                warn(profile, "missing name")
            clients[folder.name] = (folder, fm)
        else:
            warn(folder, "client folder without CLAUDE.md")
    return clients


def load_cases(clients):
    cases = []
    for slug, (folder, _) in clients.items():
        for case_dir in sorted(p for p in (folder / "cases").glob("*") if p.is_dir()):
            m = CASE_DIR.match(case_dir.name)
            if not m:
                warn(case_dir, "folder name should be YYYY-MM-DD_<type>_<cc>-<slug>")
            case_md = case_dir / "case.md"
            if not case_md.exists():
                warn(case_dir, "no case.md")
                continue
            fm = read_frontmatter(case_md)
            if fm.get("client") != slug:
                warn(case_md, f"client is {fm.get('client')!r}, folder is {slug!r}")
            if fm.get("type") not in CASE_TYPES:
                warn(case_md, f"type {fm.get('type')!r} not one of {sorted(CASE_TYPES)}")
            if fm.get("status") not in CASE_STATUSES:
                warn(case_md, f"status {fm.get('status')!r} not one of {sorted(CASE_STATUSES)}")
            if m:
                date, ctype, cc, cslug = m.groups()
                if fm.get("date") != date or fm.get("type") != ctype or fm.get("company") != f"{cc}/{cslug}":
                    warn(case_md, "date, type or company differs from the folder name")
            cases.append((case_dir, fm))
    return cases


# ---------- writing ----------

def write_csv(path, header, rows):
    buf = io.StringIO(newline="")
    w = csv.writer(buf)
    w.writerow(header)
    w.writerows(rows)
    new = buf.getvalue()
    old = None
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            old = f.read()
    if CHECK:
        if old != new:
            stale.append(str(path.relative_to(ROOT)))
        return
    if old != new:
        with path.open("w", newline="", encoding="utf-8") as f:
            f.write(new)


def check_reviews(cases):
    """Warn about missing or malformed reviews on credit reports; return summary lines."""
    known = set(LESSON_ID.findall(QUALITY.read_text(encoding="utf-8"))) if QUALITY.exists() else set()
    scores, unchanged, limit_changed = [], 0, 0
    for case_dir, fm in cases:
        if fm.get("type") != "credit-report" or fm.get("status") not in REVIEWED:
            continue
        case_md = case_dir / "case.md"
        score = fm.get("review_score", "")
        if not score:
            warn(case_md, "signed off without review_score (see the credit-report skill, Sign-off and review)")
            continue
        if score not in {"1", "2", "3", "4", "5"}:
            warn(case_md, f"review_score {score!r} is not 1-5")
            continue
        scores.append(int(score))
        unchanged += score == "5"
        if fm.get("draft_outcome") and fm.get("draft_outcome") != fm.get("outcome"):
            limit_changed += 1
        for lesson in as_list(fm.get("lessons")):
            if lesson not in known:
                warn(case_md, f"lesson {lesson!r} not found in {QUALITY.relative_to(ROOT)}")
    if not scores:
        return []
    n = len(scores)
    return [f"Credit report reviews: {n} reviewed, average score {sum(scores) / n:.1f}, "
            f"{unchanged} sent unchanged ({100 * unchanged // n}%), advice changed in {limit_changed}."]


def main():
    global CHECK
    parser = argparse.ArgumentParser(description="Rebuild the 07-Clients and 08-Companies indexes.")
    parser.add_argument("--check", action="store_true",
                        help="write nothing; report warnings and out-of-date CSVs (exit 1 if any)")
    CHECK = parser.parse_args().check

    companies = load_companies()
    networks = load_networks(companies)
    clients = load_clients()
    cases = load_cases(clients)

    cases_by_company = defaultdict(list)
    for case_dir, fm in cases:
        company = fm.get("company") or ""
        cases_by_company[company].append(fm.get("date") or "")
        if company and company not in companies:
            warn(case_dir / "case.md", f"no profile for {company!r} in 08-Companies yet")

    # links between companies, both directions
    links = defaultdict(set)
    for cid, (path, fm) in companies.items():
        for entry in as_list(fm.get("related")):
            target, link, _ = parts(entry, 3)
            links[cid].add(f"{target} ({link})")
            if COMPANY_ID.match(target):
                if target not in companies:
                    warn(path, f"related {target!r} has no profile")
                links[target].add(f"{cid} ({INVERSE.get(link, link)})")

    # 08-Companies/index.csv and people.csv
    index_rows, people_rows = [], []
    shared = defaultdict(set)
    for cid, (path, fm) in companies.items():
        people = []
        for entry in as_list(fm.get("people")):
            name, role, start, end = parts(entry, 4)
            people.append(name)
            people_rows.append([name, role, start, end, cid])
            shared[("person", norm_text(name))].add(cid)
        phones = as_list(fm.get("phones"))
        dates = sorted(cases_by_company.get(cid, []))
        index_rows.append([
            cid, fm.get("name", ""), text(fm.get("former_names")), text(fm.get("trading_names")),
            fm.get("country", ""), fm.get("status", ""), fm.get("registration", ""), fm.get("vat", ""),
            text(fm.get("domains")), SEP.join(re.sub(r"\D", "", strip_until(p)) for p in phones), text(fm.get("emails")),
            text(fm.get("addresses")), SEP.join(people), text(fm.get("network")), SEP.join(sorted(links[cid])),
            fm.get("tulip", ""), fm.get("warning_list", ""),
            fm.get("last_checked", ""), len(dates), dates[-1] if dates else "",
            str(path.relative_to(ROOT)),
        ])
        for p in phones:
            shared[("phone", norm_phone(p))].add(cid)
        for d in as_list(fm.get("domains")):
            shared[("domain", norm_domain(d))].add(cid)
        for e in as_list(fm.get("emails")):
            shared[("email", e.lower().strip())].add(cid)
        for a in as_list(fm.get("addresses")):
            shared[("address", norm_text(a))].add(cid)
        for field in ("registration", "vat"):
            if fm.get(field):
                shared[(field, norm_code(fm[field]))].add(cid)

    write_csv(COMPANIES / "index.csv",
              ["id", "name", "former_names", "trading_names", "country", "status", "registration", "vat",
               "domains", "phones", "emails", "addresses", "people", "network", "links", "tulip", "warning_list",
               "last_checked", "cases", "last_case", "path"], index_rows)
    write_csv(COMPANIES / "people.csv", ["person", "role", "from", "to", "company_id"], sorted(people_rows))
    shared_rows = sorted([t, v, SEP.join(sorted(ids))] for (t, v), ids in shared.items() if v and len(ids) > 1)
    write_csv(COMPANIES / "shared-identifiers.csv", ["type", "value", "companies"], shared_rows)
    for t, v, ids in shared_rows:
        if t in ("registration", "vat"):
            warn(COMPANIES, f"same {t} {v} in {ids}: duplicate profile?")

    # suggest links: same person plus another shared identifier, but not linked or in one network
    pair_types = defaultdict(set)
    for (t, v), ids in shared.items():
        ids = sorted(ids)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                pair_types[(a, b)].add(t)
    for (a, b), types in sorted(pair_types.items()):
        if "person" in types and types & {"phone", "address", "domain", "email"}:
            linked = any(x.startswith(b + " ") for x in links[a])
            same_net = set(as_list(companies[a][1].get("network"))) & set(as_list(companies[b][1].get("network")))
            if not linked and not same_net:
                warn(COMPANIES, f"{a} and {b} share {', '.join(sorted(types))} but are not linked: same network?")

    # 08-Companies/networks.csv
    network_rows = []
    for nid, (path, fm) in networks.items():
        members = [parts(e, 1)[0] for e in as_list(fm.get("members"))]
        profiled = [m for m in members if m in companies]
        bad = [m for m in profiled if (companies[m][1].get("status") or "") in ENDED_BADLY]
        active = [m for m in profiled if companies[m][1].get("status") == "active"]
        network_rows.append([nid, fm.get("name", ""), fm.get("pattern", ""), fm.get("status", ""),
                             text(fm.get("hub_people")), len(members), len(bad), len(active),
                             SEP.join(members), str(path.relative_to(ROOT))])
    write_csv(COMPANIES / "networks.csv",
              ["id", "name", "pattern", "status", "hub_people", "members", "ended_badly", "active",
               "member_list", "path"], network_rows)

    # 07-Clients/index.csv and cases.csv
    client_cases = defaultdict(list)
    case_rows = []
    for case_dir, fm in cases:
        client_cases[fm.get("client") or ""].append(fm.get("date") or "")
        case_rows.append([fm.get("date", ""), fm.get("client", ""), fm.get("type", ""), fm.get("company", ""),
                          fm.get("status", ""), fm.get("draft_outcome", ""), fm.get("outcome", ""),
                          fm.get("signed_off_by", ""), fm.get("review_score", ""), text(fm.get("lessons")),
                          str(case_dir.relative_to(ROOT))])
    write_csv(CLIENTS / "cases.csv",
              ["date", "client", "type", "company", "status", "draft_outcome", "outcome", "signed_off_by",
               "review_score", "lessons", "path"],
              sorted(case_rows, reverse=True))
    summary = check_reviews(cases)

    client_rows = []
    for slug, (folder, fm) in clients.items():
        if slug == "_internal":
            continue
        cid = fm.get("company_id") or ""
        if cid and cid not in companies:
            warn(folder / "CLAUDE.md", f"company_id {cid!r} has no profile in 08-Companies")
        dates = sorted(client_cases.get(slug, []))
        contacts = [c.split("|")[0].strip() for c in as_list(fm.get("contacts"))]
        client_rows.append([
            slug, fm.get("name", ""), fm.get("legal_name", ""), fm.get("member_number", ""),
            fm.get("status", ""), fm.get("membership", ""), fm.get("member_since", ""), fm.get("country", ""),
            fm.get("city", ""), fm.get("sector", ""), fm.get("trade_role", ""), cid,
            fm.get("account_manager", ""), SEP.join(contacts), len(dates), dates[-1] if dates else "",
            str(folder.relative_to(ROOT)),
        ])
    write_csv(CLIENTS / "index.csv",
              ["client", "name", "legal_name", "member_number", "status", "membership", "member_since",
               "country", "city", "sector", "trade_role", "company_id", "account_manager", "contacts",
               "cases", "last_case", "path"], client_rows)

    print(f"Indexed {len(companies)} companies, {len(networks)} networks, {len(people_rows)} people, "
          f"{len(client_rows)} clients, "
          f"{len(case_rows)} cases. {len(shared_rows)} shared identifiers.")
    for line in summary:
        print(line)
    if warnings:
        print(f"\n{len(warnings)} warning(s):")
        for w in warnings:
            print(f"  - {w}")
    if CHECK:
        if stale:
            print("\nOut of date (run without --check to rebuild): " + ", ".join(stale))
            return 1
        print("\nAll indexes up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
