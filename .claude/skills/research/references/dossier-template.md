# Dossier template

## Case folder

`07-Clients/<client>/cases/YYYY-MM-DD_research_<cc>-<company-slug>/`, with a `case.md` (see [07-Clients](../../../../07-Clients/README.md#cases)). Research for no client goes in `07-Clients/_internal/cases/`. When the research serves a credit or KYC report, use that report's case folder instead; research done earlier as its own case stays there and the report links to it.

| File | Holds |
|---|---|
| `dossier.md` | The findings, every fact tagged `[Sn]` |
| `sources.md` | The numbered sources the tags resolve to |
| `search-log.md` | Every search including empty ones, the pivot rounds, blocked pages |

---

## dossier.md

```markdown
# Research dossier — <Legal name>

| | |
|---|---|
| **Subject** | <Legal name> (<country>, <registration number>) |
| **Requested by** | <member / team member> · for <credit report / KYC / collection / warning / general> |
| **Researched** | <DD/MM/YYYY> by Claude · depth: <Full / Quick check — not exhaustive> |
| **Pivot rounds** | <n> · saturation <reached / not reached: why> |
| **AgroCheck database** | <result of the team member's search, or "⚠️ Not yet checked"> |
| **Status** | ⚠️ Draft — to be reviewed by a team member |

## 1. Summary

<4–8 lines: who the company really is, what it does, how long it has existed, who is behind it, and the most important findings.>

**Key findings**
- <the 3–7 facts that matter most, each with [Sn]>

**Red flags** (<count>) · **Green flags** (<count>) — details in section 11.

**Biggest gaps:** <what couldn't be established and why>

## 2. Identity and registration

| Field | Value | Source |
|---|---|---|
| Legal name | | |
| Trading names / brands | | |
| Earlier names (with dates) | | |
| Legal form | | |
| Registration number / register | | |
| VAT number | <number> — <VALID / INVALID> (checked <date>) | |
| Other IDs (LEI, EORI, D-U-N-S, EIN, RUC, NIT…) | | |
| Status | Active / dissolved / in liquidation / struck off | |
| Incorporated | | |
| Registered address | | |
| Trading / operating address | | |
| Registered activities (codes + text) | | |
| Share capital | | |
| Branches / registrations in other countries | | |

**Filing history** — the notable events in date order (appointments, resignations, address and name changes, capital changes, late filings).

## 3. People

One block per person (officers, owners/UBOs, registered agent, signatories, people named on the website or LinkedIn as running it).

### <Full name> — <role(s)> since <date>
- **Role history at the subject:** <appointed / resigned dates, share %> [Sn]
- **Other companies (current):** <name, country, role, status> [Sn]
- **Other companies (past):** <name, country, role, end date, how it ended: dissolved / bankrupt / struck off> [Sn]
- **Insolvency, disqualification, court cases:** <found / none found> [Sn]
- **Sanctions / PEP:** <checked lists, result> [Sn]
- **Adverse media:** <found / none found, languages searched> [Sn]
- **Professional profile:** <LinkedIn, earlier employers, location> [Sn]

## 4. Corporate network

The companies linked to the subject through people, addresses, phones, domains or ownership.

| Company | Country | Link to subject | Status | Notes (insolvency, adverse) | Source |
|---|---|---|---|---|---|

<Optional text diagram of the network, e.g.:>

```
John Doe ──director── SUBJECT BV (2025–)
   │
   ├──director── Old Flowers BV (2019–2023) ── bankrupt 03/2023
   └──director── Doe Trading Ltd (UK, 2021–) ── same phone as SUBJECT
```

**Look-alike companies ruled out:** <name — why it is not the same entity>

## 5. Addresses and premises

| Address | Type (registered / trading / delivery) | What it is (Street View, property data) | Other companies at this address | Source |
|---|---|---|---|---|

## 6. Online presence

- **Website:** <URL> · live / offline · what it shows · imprint matches register? [Sn]
- **Domain:** registered <date> via <registrar> · last changed <date> · registrant <hidden / name> · earliest Wayback capture <date> · first TLS certificate <date> [Sn]
- **Email:** <own domain / webmail> · MX set up? [Sn]
- **Related domains:** <same IP, same analytics ID, look-alikes> [Sn]
- **Social media:** <platform — handle — created / active since — followers — what it shows> [Sn]
- **Reviews and complaints:** <platform — rating — count — themes> [Sn]
- **Images:** <reverse image results — original / stock / taken from another company> [Sn]
- **Phone numbers:** <number — type — other companies using it> [Sn]

## 7. Trade activity

- **What they say they do:** [Sn]
- **Evidence they actually do it:** shipments, certifications, association memberships, trade fairs, auction presence, named customers/suppliers, job ads, trade press [Sn]
- **Countries traded with:** [Sn]
- **Size indicators:** employees, fleet, premises, volumes [Sn]

## 8. Financials

| Year | Revenue | Profit | Equity / net worth | Working capital | Total assets | Source |
|---|---|---|---|---|---|---|

<Whether accounts are filed, on time, and what the trend shows. "No accounts published" if so, and whether that's normal for the legal form and country.>

## 9. Legal, insolvency and regulatory

| Check | Scope searched | Result | Source |
|---|---|---|---|
| Insolvency / bankruptcy | <registers, countries> | | |
| Court cases / judgments | | | |
| Produce disputes (PACA / DRC) | | | |
| Liens, charges, UCC filings | | | |
| Regulator actions / warnings | | | |

## 10. Sanctions, PEP and adverse media

| Name checked | Lists / sources | Languages | Result | Source |
|---|---|---|---|---|

## 11. Flags

| | Flag | Evidence | Source |
|---|---|---|---|
| 🔴 | <red flag> | | |
| 🟢 | <green flag> | | |

## 12. Timeline

| Date | Event | Source |
|---|---|---|

## 13. Conflicts and gaps

**Conflicting information:** <fact — source A says X, source B says Y>

**Not found / not public:** <what was searched for and not found>

**Inferences** (not facts): <inference — what it rests on>

## 14. To check by a team member

- [ ] AgroCheck database: <exact names, addresses, phones to search>
- [ ] Paid databases: <what, in which database>
- [ ] Pages that blocked automated access: <URL — what to look for>
- [ ] Questions to ask the member or the company: <e.g. EIN, officers' names, trade references>
```

---

## sources.md

One row per source: URL, date checked, and what it shows in one line or a short quote. For pages that change or vanish (websites, social posts), add the Wayback snapshot URL when one exists.

```markdown
# Sources — <Legal name>

| ID | Source | URL | Checked | What it shows |
|---|---|---|---|---|
| S1 | Florida Division of Corporations | https://… | 29/11/2026 | Status active, doc. no. P26000040230, filed 12/03/2026 |
```

## search-log.md

Negative results belong here, specific enough to repeat: "OpenSanctions: company + 2 officers — no match (29/11/2026)". The dossier summarises them in sections 9, 10 and 13.

```markdown
# Search log — <Legal name>

## Round 1 — identifiers: <list>
| Lane | Query / source | Result | New pivots |
|---|---|---|---|

## Round 2 — new pivots: <list>
…

## Saturation
<Reached in round n: no new relevant entities / Not reached: why>

## Blocked or not accessible
| URL | Why | Fallback used |
|---|---|---|
```
