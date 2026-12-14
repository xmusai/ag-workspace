---
name: research
description: Research a company down to the people and companies behind it, from every public source in every relevant country, into a sourced dossier. Use when asked to research or background-check a company; when asked whether a customer is legit or who is behind it; and as the research step of a credit report or KYC report.
---

# Research

Build a **dossier**: everything publicly knowable about one company, its people and its network, each fact tied to a source, each gap named.

The bar is **saturation**, not an answer. Fraud in the flower and produce trade hides one hop away from the subject: the director's earlier company that went bankrupt, the twenty firms at one address, the look-alike of a reputable name. The first search finds the website; the **pivots** find the **phoenix**. The work is done when a full pivot round turns up nothing new.

## Rules

- **Sources.** Every fact carries a source ID `[Sn]`; an inference is labelled as one and names what it rests on. "Searched, nothing found" is a finding and gets recorded.
- **People in their business role.** Directorships, ownership, insolvencies, disqualifications, court cases, sanctions, PEP status, professional history. Private life stays out unless it bears on the business (e.g. a company run from a private house).
- **Public access only.** Use what any visitor can open. When a page blocks automated access, try the browser tool if one is available, then hand the URL to a team member via the dossier's to-check list.
- **Facts and flags, no verdict.** Credit advice belongs to the `credit-report` skill and a team member.

## References

| File | Reach for it |
|---|---|
| `references/sources.md` | Every run: sources by category (registers, sanctions, insolvency, media, web, social, address, industry, trade data) |
| `references/countries.md` | For each country involved: registers, insolvency, courts, gazettes |
| `references/playbook.md` | Every run: name variants, local-language keywords, the searches for each pivot type, red and green flags |
| `references/dossier-template.md` | Before writing: the case folder, `dossier.md`, `sources.md`, `search-log.md` |

## Steps

### 1. Pin the subject

Collect every identifier from the request: legal and trading names, country, address, registration and VAT numbers, website, email, phone, people, the requesting member, and the purpose (credit, KYC, collection, warning).

Then search what we already know: follow *Finding a company* in `08-Companies/README.md` with every identifier. A hit gives you the profile and earlier dossiers to start from: reuse their findings, check status, insolvency, sanctions and the Warning List again, and add every identifier they hold to your pivots.

**Done when** one entity is identified and the `08-Companies` search is done. If two or more could match, list them with what tells them apart and ask which one. Then create the case folder (see the template).

### 2. Start the database check

Claude has no access to the AgroCheck database. Ask the user to search the full list, the Warning List and the bankruptcy list for every name variant, earlier name, address, phone, domain and person, and keep researching while they do. When `credit-report` invoked this skill and already has the result, use that.

**Done when** the request is sent or the result is already in hand. A Warning List hit goes to the top of the dossier when it arrives.

### 3. Fix the anchor

Find the official register record in the country of registration (`countries.md`): exact legal name, number, legal form, status, incorporation date, registered address, officers, filing history. Check the VAT number in VIES or the national equivalent.

**Done when** the register record is in hand with number and status, or its absence is recorded with every register searched. Everything later hangs off the anchor, so a wrong one wastes the run.

### 4. Fan out the lanes

Run the five lanes. With subagents available, launch one per lane in the same turn and give each: the anchor identifiers, the paths of `sources.md`, `countries.md` and `playbook.md` with the sections for its lane, and this return contract:

> Every finding as: fact · URL · date checked · short quote or what the page shows. Every search that found nothing (query + source). Every new pivot (name, company, address, phone, email, domain, number) not in the identifiers you were given.

Without subagents, work the lanes in order yourself.

| Lane | Covers | Sections |
|---|---|---|
| **A. Registers** | Register record and history, earlier names, filed accounts and figures, charges, LEI, foreign branches | sources §1, countries |
| **B. People & network** | Every officer, owner, UBO and agent: all their current and past companies and how those ended | sources §1, countries, playbook §Pivots |
| **C. Legal & risk** | Insolvency, courts, PACA/DRC, sanctions, PEPs, leaks, regulators, adverse media in every relevant language | sources §2–4, countries, playbook §Keywords |
| **D. Footprint** | Website and its history, domain and certificates, email, social, reviews, images, address, phone | sources §5–7 |
| **E. Trade** | Trade press, associations, fair exhibitor lists, certifications, Blue Book, shipment records, named customers and suppliers, job ads | sources §8–9 |

**Done when** every lane has returned and every source in its sections was searched or recorded as unreachable.

### 5. Pivot to saturation

Gather the new pivots from all lanes and run the searches for each pivot type (`playbook.md` §Pivots), then pivot on what those turn up. Log each round in `search-log.md`.

**Done when** a full round yields no new relevant entity: same people, same address or phone, same trade, or adverse. If the network is too large to exhaust (dozens of companies), cover the entities closest to the subject, list the rest, and record why saturation was not reached.

### 6. Reconcile

Corroborate decisive facts (insolvency, sanctions, Warning List, status) at the primary source, and other key facts with a second independent source where one exists. List disagreeing sources side by side under Conflicts. Name each look-alike entity ruled out, and why.

**Done when** every decisive fact rests on a primary source and every conflict is listed.

### 7. Write the dossier

Fill `dossier.md`, `sources.md` and `search-log.md` per the template. Dense means every fact found, in its section, with dates, figures and `[Sn]`; the summary gives the picture in under a minute. Write in English; quote foreign-language sources in the original with a translation.

**Done when** every template section holds findings or "Searched, nothing found", and every fact carries a source ID that resolves in `sources.md`.

### 8. Update the company profile

Follow *Updating a profile* in `08-Companies/README.md`: create or update the profile, record every linked company with its link type, create or update the **network** when the phoenix rule in *Networks* is met, add this case to *History*, rebuild the indexes, and follow up on what the rebuild prints about this company. Identifiers it shares with other companies are pivots: run them before handing over.

**Done when** the README's done condition holds.

### 9. Hand over

Tell the user in a few lines: who the company is, the decisive findings and flags, any network it belongs to (with how many of its companies ended badly), the biggest gaps, and what a team member must check. Link the dossier. When the research serves a credit or KYC report, offer to continue with that skill.

## Quick check

When the user asks for a quick check: steps 1–3, lane C, a first pass of lane D, no pivot rounds, then steps 7–9. Label the dossier **Quick check — not exhaustive**.
