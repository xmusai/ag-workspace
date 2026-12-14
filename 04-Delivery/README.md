# 04 — Delivery

How we deliver each service, step by step: the process, templates and tools. What each service *is* and costs is in [05-Product](../05-Product/services.md).

| Service | Process file | Owner | Volume | Status |
|---|---|---|---|---|
| Company research (dossiers) | [research/](research/README.md) | Whole team · Claude skill `research` | ⚠️ | Draft v1 · Claude skill live |
| Credit reports | [credit-reports/](credit-reports/README.md) · [quality rules](credit-reports/quality.md) | Whole team (shared) | [~150 / month](../CONTEXT.md#key-numbers) | Draft v1 · Claude skill live, learning from reviews |
| KYC reports | [kyc-reports/](kyc-reports/README.md) | ⚠️ To add | ⚠️ | Skeleton |
| Collection letters & reminders | [collections/](collections/README.md#part-1-collection-letters--reminders) | Laura Veenstra | ⚠️ | Skeleton |
| Debt collection (AgroCheck Collections) | [collections/](collections/README.md#part-2-debt-collection-agrocheck-collections) | ⚠️ To add | ⚠️ | Skeleton |
| Warning List entries | [warning-list.md](warning-list.md) | ⚠️ To add | ⚠️ | Skeleton |
| Database advices | [credit-reports/](credit-reports/README.md) (same research, shorter answer) ⚠️ To confirm | Whole team | ⚠️ | — |

## Where the work for each request goes

This folder holds **how** we work. The work itself goes in the client's folder: one case folder per request in `07-Clients/<client>/cases/`, named `YYYY-MM-DD_<type>_<company id>` ([07-Clients](../07-Clients/README.md#cases)). What we learn about the company checked goes into its profile in [08-Companies](../08-Companies/README.md).

```
07-Clients/bloemen-trading-bv/cases/2026-11-23_credit-report_ke-example-flowers-ltd/
├── case.md                               ← status, checks before sending, draft reply (internal only)
├── dossier.md · sources.md · search-log.md ← the research
├── report.draft.json · report.json        ← Claude's draft, and the data after review
└── credit-report_example-flowers-ltd.pdf  ← what the member gets
```

| Service | Case type | Templates |
|---|---|---|
| Research (on its own) | `research` | — |
| Credit reports | `credit-report` | `credit-reports/templates/` |
| KYC reports | `kyc-report` | ⚠️ To add |
| Collection letters and cases | `collection` | `collections/templates/` |

Templates are reusable drafts (emails to members, letters to debtors). Fill in a copy in the case folder; never edit the template for a single case.

**Confidential.** Case material is about real companies and lives only in 07-Clients and 08-Companies. The examples in this folder are fictional or anonymised.

## The service flow

```
Check a customer ──► Credit / KYC report ──► Trade ──► Invoice unpaid?
                                                            │
                                     Reminder day 7 ◄───────┘
                                            │
                                     Reminder day 15
                                            │
                                     Personal contact
                                            │
                                     Debt collection
```

_Last updated: 14 December 2026_
