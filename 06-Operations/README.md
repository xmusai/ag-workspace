# 06 — Operations

How the business runs behind the services: money in, admin, systems and the Claude skills that automate our work.

| Area | Where | Owner | Status |
|---|---|---|---|
| Finance & invoicing | This file, below | Laura Veenstra | Skeleton |
| Systems & tools | This file, below | ⚠️ To add | Skeleton |
| AI skills (Claude) | [ai-skills/](ai-skills/README.md) | Andres Mendivelso | 2 skills live |
| Legal & policies | [legal/](legal/README.md) | ⚠️ To add | Skeleton |

## Finance & invoicing

**Owner:** Laura Veenstra · **Backup:** ⚠️ To add

| What gets invoiced | When | How |
|---|---|---|
| Membership fee | Up front, before the membership starts; then yearly | Invoice, or ByRival direct debit |
| Extra database advices (beyond the plan, see [Services §1](../05-Product/services.md#1-subscription--database-access)) | Monthly, at the end of the month | Invoice |
| Extra credit reports (beyond the plan) | Monthly ⚠️ To confirm | Invoice |
| Credit reports for non-members | ⚠️ Per report, before or after delivery? | ⚠️ |
| KYC reports | ⚠️ To add | ⚠️ |
| Collection fees | When money is collected: success fee deducted from the payout ⚠️ To confirm; admin fee always | ⚠️ |

All prices exclude 21% VAT where applicable.

**Open questions**
- [ ] Accounting software?
- [ ] How are included reports and letters counted per member? (Open question in [CURRENT.md](../CURRENT.md#open-questions-for-the-team).)
- [ ] Collected money: held on a third-party account (*derdengeldenrekening*) before payout?
- [ ] Month-end routine: who runs it and what's the checklist?

## Systems & tools

| System | Used for | Notes |
|---|---|---|
| AgroCheck database | Member lookups, Warning List, bankruptcies | See [database](../05-Product/database.md) |
| Website + register form | Sign-ups, contact, blog | [agro-check.nl](https://www.agro-check.nl/en) |
| Email (info@, collections@) | Requests in, reports out | ⚠️ Domain question: see [CURRENT.md](../CURRENT.md) |
| ByRival | Direct-debit payments | |
| Credit report generator | PDF reports in our layout, and the draft-versus-final comparison for reviews | [tools](../04-Delivery/credit-reports/tools/) |
| Claude (this workspace) | Drafting reports and documents | [ai-skills](ai-skills/README.md) |
| Markdown to PDF | Dossiers and other files as AgroCheck-styled PDFs (Chrome; Edge on Windows) | [tools/md_to_pdf.py](tools/md_to_pdf.py) · `python3 06-Operations/tools/md_to_pdf.py <file.md>` |
| Index builder | Search indexes for [clients](../07-Clients/README.md) and [companies](../08-Companies/README.md), and the credit report review summary | [tools/build_indexes.py](tools/build_indexes.py) · run after every case; `--check` to check without writing |
| ⚠️ Paid external databases | Company data for credit reports | To list |
| ⚠️ Accounting, CRM, newsletter tool | | To list |

## Legal and policies

Terms, contracts and the policies still to write: [legal/](legal/README.md).

_Last updated: 14 December 2026_
