# CURRENT.md — What's happening now

The live status of the workspace and the business. Update it whenever priorities change or something gets done.

## Focus right now

1. **Credit reports with Claude.** Use the `credit-report` skill on real requests. The team member who signs off each report gives a review (score 1-5 and the reason for every change), which Claude turns into [quality rules](04-Delivery/credit-reports/quality.md). Andres reviews the rules monthly. Also get the open process questions answered ([credit-reports](04-Delivery/credit-reports/README.md#open-questions)).
2. **Fill in the team.** Roles, contact details and backups for every team member ([team](01-Company/team/README.md)).
3. **Fill 07-Clients.** Export the client list from the online database (name, member number, membership, country, contact) so every client gets a folder; until then, folders are created as cases come in ([07-Clients](07-Clients/README.md)).
4. **Write down the other delivery processes.** KYC reports and collections are only sketched ([kyc-reports](04-Delivery/kyc-reports/README.md), [collections](04-Delivery/collections/README.md)).

## In progress

| Item | Where | Status |
|---|---|---|
| Test credit report and research on a Polish importer (internal) | `07-Clients/_internal/cases/` (local only, not on GitHub) | ⚠️ Draft: waiting for database check, balance sheet, sign-off and the first review |

## Open questions for the team

**Company and contact**
- [ ] Main phone number: +31 (0)297-785 753 (home page) or +31 6 55 85 39 23 (contact page)?
- [ ] Email domain: agro-check.nl or agrocheck.com? The website footer and the credit report header use agrocheck.com.
- [ ] Founding year: 2013 (public sources) vs "25+ years of experience" (website).
- [ ] Is it Royal **Anthos** (website) or Royal **Anthura** (our earlier notes)? May we name clients publicly?
- [ ] Roles of Bart, Tessa and Laura.

**Product and pricing**
- [ ] Credit reports included per membership: "2 / 10 / 20" (home page) or "10 / 20 extra" (register page)?
- [ ] Are the €35 / €45 report prices current? What does the asterisk on the help page mean?
- [ ] KYC report price and turnaround.
- [ ] Debt collection success-fee % and admin fee.
- [ ] Tulip ranking: what do scores 2, 3 and 4 mean?
- [ ] Is a *pre-collection letter* the same as a *collection letter / reminder*?
- [ ] Do day 7 and day 15 count from the invoice due date or from hand-over?

**Credit report process**
- [ ] Which external databases do we use, and in what order?
- [ ] How is the credit limit worked out?
- [ ] Where is each report logged (to count included reports and invoice extras)? `07-Clients/cases.csv` now lists every case per client.
- [ ] Credit report reviews: how do team members prefer to give them: telling Claude, filling in the *Review* section of `case.md`, or a short form?
- [ ] How old may a fact from an earlier case be before we check it again? Set at 6 months for now ([08-Companies](08-Companies/README.md#finding-a-company)).

## Ideas / next up

- `collection-letter` skill — day-7 and day-15 reminders
- `kyc-report` skill — risk profile (sanctions, PEPs, UBOs)
- `new-member` skill — Mark's follow-up steps
- Marketing: a blog / newsletter calendar built on the fraud-warning articles

## Recent changes

| Date | Change |
|---|---|
| 14/12/2026 | **Workspace renamed to AG.** GitHub repo is now [xmusai/ag-workspace](https://github.com/xmusai/ag-workspace) (old links redirect); installs go to `~/AG/ag-workspace` (installs in the old folder keep updating there); `AG_DIR` replaces `AGROCHECK_DIR` (the old name still works); onboarding says "Welcome to the AG workspace". The company stays *AgroCheck* everywhere. |
| 14/12/2026 | **Windows support.** New `install.ps1` (`irm …/install.ps1 \| iex`): installs or updates, turns the skill symlinks into folder junctions so Windows sees the skills, finds the right Python command. `.gitattributes` keeps line endings identical on every system. The Python tools print UTF-8 on Windows; `md_to_pdf.py` finds Chrome or Edge on Windows. README has both install commands. ⚠️ Not yet tested on a Windows PC. |
| 14/12/2026 | **Onboarding.** New `onboarding` skill: on a computer without a profile Claude opens with "Welcome to the AgroCheck workspace", asks who the person is and how they work, and writes `CLAUDE.local.md` (local, gitignored) and their public team profile. A SessionStart hook in `.claude/settings.json` triggers it; `install.sh` ends with `claude "/onboarding"`; CLAUDE.md tells Claude to follow `CLAUDE.local.md`. Team profile template: no phone or email (public repo). |
| 14/12/2026 | **On GitHub (public):** [xmusai/agrocheck-workspace](https://github.com/xmusai/agrocheck-workspace). Install or update on any computer with the `install.sh` one-liner in [README.md](README.md). `.gitignore` keeps 07-Clients, 08-Companies, leads and proposals local; CLAUDE.md rule 7 says so. Personal contact details removed from Andres's team profile. |
| 14/12/2026 | **Review loop for credit reports.** New [quality.md](04-Delivery/credit-reports/quality.md) (Do / Avoid rules, candidates, gold examples) learnt from the team's reviews. `credit-report` skill: reads it before every report, keeps `report.draft.json`, and at *Sign-off and review* records a score 1-5 and the reasons, compares draft and final with the new `tools/review_diff.py`, and turns each reason into a lesson. `case.md` gets `draft_outcome`, `review_score`, `lessons` and a *Review* section; `cases.csv` shows them and `build_indexes.py` checks them, prints a review summary, and has `--check` and `--help`. Dictionary: Draft, Gold example, Lesson, Quality rules, Review, Sign-off. |
| 14/12/2026 | **Workspace audit fixes.** Prices and package contents now only in 05-Product (removed from CONTEXT, Sales, Collections, Operations); database counts owned by `database.md`; credit-reports README rewritten to match the skill; a real client report moved from `04-Delivery/credit-reports/examples/` to `07-Clients/_internal/reference/` (rule 7); deleted test-company examples replaced with fictional *Example Flowers Ltd*; marketing and sales pointers moved from 04-Delivery to 07-Clients / 08-Companies; ⚠️ To confirm added to unconfirmed website claims, phone and email; *client* instead of *member* in collections; *debtor report* removed from services and the skill description; client `_template/` gets `documents/` and `cases/`. |
| 30/11/2026 | Networks added to 08-Companies: `networks/<id>.md` collects every company behind the same people (phoenix chains); profiles get `network` and typed `related` links (predecessor, successor, same person…); the index script writes `networks.csv`, shows links both ways, and flags companies that share a person and a phone, address, domain or email but are not linked. |
| 30/11/2026 | New `07-Clients/` (one folder per client: profile `CLAUDE.md`, `log.md`, `documents/`, `cases/`) and `08-Companies/` (one living profile per company checked, by id `<country>/<slug>`). Case folders moved out of `04-Delivery` into the client folders; `working-notes.md` became `case.md`. Generated indexes (`index.csv`, `people.csv`, `shared-identifiers.csv`, `cases.csv`) built by `06-Operations/tools/build_indexes.py`. `research` and `credit-report` skills now search 08-Companies first and update it after. The first test case deleted. |
| 30/11/2026 | Andres Mendivelso added to the company structure as AI Architect: profile renamed to `andres-mendivelso.md`, owner of the AI workspace & skills in *Who handles what*, listed in About Us, the skills catalogue and CLAUDE.md; *AI Architect* and *Skill* added to the dictionary. |
| 30/11/2026 | Folder gaps filled. `kyc-reports.md` and `collections.md` are now folders (`kyc-reports/reports/`, `collections/letters/`, `cases/`, `templates/`); `credit-reports/templates/` and `warning-list.md` added. Sales: empty `Active-clients/` and `Inactive-clients/` replaced by `leads/` and `proposals/`. Marketing: `newsletter/`, `blog/`, `social/`, `brand/`. New `01-Company/partners.md` and `06-Operations/legal/`. |
| 30/11/2026 | Dictionary moved to the root as `DICTIONARY.md`; every term links to the file that explains it; CLAUDE.md tells Claude when to look terms up and to add missing ones. |
| 30/11/2026 | `research`, `credit-report` and CLAUDE.md rewritten with the `writing-for-agents` skill: shorter triggers, a clear end point for each step, country sources split into `research/references/countries.md`, `credit-report` now uses the PDF generator and `research`. |
| 29/11/2026 | `research` skill added: exhaustive company research with a source catalogue for 60+ countries, pivot playbook and dossier template. `credit-report` step 3 now uses it. |
| 29/11/2026 | Workspace restructured into 01-Company … 06-Operations + 99-Archive, with CLAUDE.md, CONTEXT.md, CURRENT.md and REFERENCES.md at the root. Old root README archived. |
| 29/11/2026 | Facts updated from agro-check.nl: address, KvK, VAT, phone, database figures (45,000+ / 3,500+), report prices, membership contents, No Cure = No Pay, Tulip ranking. |
| 23/11/2026 | `credit-report` skill and PDF generator added; first report (a test, deleted 30/11/2026). |
| 23/11/2026 | First drafts: About Us, What We Do, Workforce, Dictionary. |

_Last updated: 14 December 2026_
