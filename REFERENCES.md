# REFERENCES.md — Links, sources and tools

The external links this workspace relies on. Add new ones here when more than one file uses them.

## AgroCheck's own channels

| What | Link |
|---|---|
| Website (EN) | [agro-check.nl/en](https://www.agro-check.nl/en) |
| Sign-up / memberships | [agro-check.nl/register?en](https://www.agro-check.nl/register?en) |
| KYC | [agro-check.nl/en/kyc](https://www.agro-check.nl/en/kyc) |
| Debt collections | [agro-check.nl/en/debt-collections](https://www.agro-check.nl/en/debt-collections) |
| Help / FAQ | [agro-check.nl/en/help](https://www.agro-check.nl/en/help) |
| About | [agro-check.nl/en/about](https://www.agro-check.nl/en/about) |
| Contact | [agro-check.nl/en/contact](https://www.agro-check.nl/en/contact) |
| Blog | [agro-check.nl/en/blog](https://www.agro-check.nl/en/blog) |
| Member database (login) | [agro-check.nl/en/reports/companies](https://www.agro-check.nl/en/reports/companies) |
| LinkedIn | [linkedin.com/company/agro-check](https://www.linkedin.com/company/agro-check) |
| Facebook | [facebook.com/AgroCheck](https://www.facebook.com/AgroCheck) |
| Instagram | [instagram.com/agrocheck_nl](https://www.instagram.com/agrocheck_nl) |

## Partners and associations

What each relationship involves: [partners](01-Company/partners.md).

| Who | Link | Who they are |
|---|---|---|
| Atradius | [atradius.nl](https://atradius.nl) | Credit insurer |
| Asocolflores | [asocolflores.org](https://asocolflores.org) | Colombian flower exporters' association |
| Expoflores | [expoflores.com](https://expoflores.com) | Ecuadorian flower exporters' association |
| Royal Anthos | [anthos.org](https://anthos.org) | Dutch trade association for flower bulbs and nursery stock |

## Research sources (credit and KYC reports)

| Source | Use for |
|---|---|
| [EU VIES](https://ec.europa.eu/taxation_customs/vies/) | Checking EU VAT numbers (VALID / INVALID) |
| [KvK](https://www.kvk.nl) | Dutch company register |
| [OpenCorporates](https://opencorporates.com) | Company registers worldwide |
| [OFAC Sanctions List Search](https://sanctionssearch.ofac.treas.gov/) | US sanctions |
| [EU Sanctions Map](https://www.sanctionsmap.eu) | EU sanctions |
| [FloralDaily](https://www.floraldaily.com), [FreshPlaza](https://www.freshplaza.com) | Trade press, news on defaulters |
| ⚠️ To add | The paid external databases the team uses |

## Press about AgroCheck

- [FreshPortal — "Wat is AgroCheck"](https://www.freshportal.com/nl/vgv/wat-is-agrocheck?hsLang=en)
- [FloralDaily — "If you see how much money disappears in this industry…"](https://www.floraldaily.com/article/9611220/if-you-see-how-much-money-disappears-in-this-industry-it-s-truly-bizarre)
- [FloralDaily — "Avoid fines or worse with KYC Check from AgroCheck"](https://www.floraldaily.com/article/9504675/avoid-fines-or-worse-with-kyc-check-from-agrocheck/)

## Company profiles

- [Crunchbase](https://www.crunchbase.com/organization/agrocheck)
- [village.ai](https://village.ai/company/agro-check)

## Internal tools

| Tool | Where | What it does |
|---|---|---|
| Credit report PDF generator | [04-Delivery/credit-reports/tools](04-Delivery/credit-reports/tools/) | Turns a JSON file into a report in the AgroCheck layout; `review_diff.py` lists what a reviewer changed in Claude's draft |
| Index builder | [06-Operations/tools/build_indexes.py](06-Operations/tools/build_indexes.py) | Rebuilds the search indexes of 07-Clients and 08-Companies and prints the credit report review summary; run after every case, `--check` to check without writing |
| Markdown to PDF | [06-Operations/tools/md_to_pdf.py](06-Operations/tools/md_to_pdf.py) | Turns a dossier or other markdown file into a PDF with the AgroCheck header; needs Google Chrome |
| Claude skills (`credit-report`, `research`…) | [06-Operations/ai-skills](06-Operations/ai-skills/README.md) | The catalogue of Claude's step-by-step processes |
| ByRival | ⚠️ Add link | Direct-debit payments for memberships |

_Last updated: 14 December 2026_
