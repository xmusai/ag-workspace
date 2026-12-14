# 07 — Clients

One folder per client: who they are, how to work with them, and every case we have delivered for them. Over time this becomes our full overview of every client.

**Local only.** Everything here except this README, `_template/` and `_internal/README.md` is kept out of GitHub by `.gitignore`: client data never leaves the team's computers through the repo. What we know about the **companies we check** for them lives in [08-Companies](../08-Companies/README.md).

**Who gets a folder:** every client, meaning every company that pays us for something. That includes members and one-off clients (e.g. a single collection case). Ex-members keep their folder with `status: inactive`. Leads stay in [03-Sales/leads](../03-Sales/leads/README.md) until they buy.

## Structure

```
07-Clients/
├── README.md                 this file
├── index.csv                 generated: one line per client
├── cases.csv                 generated: one line per case, all clients
├── _template/                copy this to start a client
├── _internal/                work done for AgroCheck itself (e.g. Warning List research, tests)
│   ├── cases/
│   └── reference/            internal reference copies (e.g. a real report used for tone)
└── bloemen-trading-bv/       one folder per client, named by company slug (fictional example)
    ├── CLAUDE.md             the client profile (Claude loads it when working in this folder)
    ├── log.md                dated timeline: calls, emails, complaints, renewals
    ├── documents/            membership agreement, signed contracts
    └── cases/
        ├── 2027-01-08_credit-report_ke-example-flowers-ltd/
        └── 2027-01-10_collection_ec-rosas-del-sur-sa/
```

**Folder name:** the client's company name as a slug: lower case, hyphens, legal form kept (`bloemen-trading-bv`). The member number goes in the profile. If two clients share a slug, add the country code (`bloemen-trading-bv-ke`).

## The client profile (`CLAUDE.md`)

Frontmatter with the facts the index reads, then a short body: who they are, what they use us for, and how to work with them. Claude loads this file every time it works in the folder, so keep it to what changes how we serve the client. History goes in `log.md`, and delivered work goes in `cases/`.

## Cases

One folder per request, in the client's `cases/`:

`YYYY-MM-DD_<type>_<company id with - for />`, e.g. `2027-01-08_credit-report_ke-example-flowers-ltd`

| Type | For | Process |
|---|---|---|
| `research` | A dossier on its own | [Research](../04-Delivery/research/README.md) |
| `credit-report` | A credit report | [Credit reports](../04-Delivery/credit-reports/README.md) |
| `kyc-report` | A KYC report | [KYC reports](../04-Delivery/kyc-reports/README.md) |
| `collection` | Collection letters, and the collection case if it goes further | [Collections](../04-Delivery/collections/README.md) |

Because the company id is in the folder name, `07-Clients/*/cases/*_ke-example-flowers-ltd` finds every case on one company across all clients.

Every case folder has a `case.md`: frontmatter for the index, then the working notes (status, what to check before sending, the draft reply). The service's process file lists the other files.

```markdown
---
type: credit-report          # research | credit-report | kyc-report | collection
date: 2027-01-08
client: bloemen-trading-bv   # folder name, or _internal
company: ke/example-flowers-ltd
status: draft                # draft | signed-off | sent | closed
outcome: NO · €0 · prepaid only
signed_off_by:
# credit reports only, filled in at sign-off:
draft_outcome: NO · €0 · prepaid only   # Claude's advice as drafted; never changed afterwards
review_score:                # 1-5, given by the team member who signed off
lessons: []                  # ids of the lessons in 04-Delivery/credit-reports/quality.md
---
```

A credit report's `case.md` ends with a **Review** section. The team member who signs off may fill it in directly, or tell Claude, who fills it in:

```markdown
## Review

**Score:** <1-5> · **Reviewed by:** <team member> · **Date:** <DD/MM/YYYY>

**Changes** (from `review_diff.py`, with the reason for each):
- <field>: <before> → <after>. Why: <reason>

**Always / never:** <anything Claude should always or never do>

**Lessons:** <Q-ids, new or matched, see quality.md>
```

Scores: 5 = sent as drafted, 4 = small edits, 3 = real corrections, 2 = large parts rewritten, 1 = unusable. How the review feeds back into the next reports: [Credit report quality](../04-Delivery/credit-reports/quality.md).

**A signed-off case is frozen.** It records what we told this client on that date. New facts go into a new case and into the company profile, never back into an old case.

## Rules

- **Confidential.** A client's folder holds their business and the companies they trade with. Nothing in it goes to marketing or to another client. Never tell a client that another client checked the same company.
- **After every credit report**, record the team member's review (above).
- **After every case**, update the company profile in [08-Companies](../08-Companies/README.md#updating-a-profile) and rebuild the indexes.
- **Indexes are generated.** Never edit `index.csv` or `cases.csv` by hand. Rebuild them from the workspace root:

  ```
  python3 06-Operations/tools/build_indexes.py
  ```

## Adding a client

1. Copy `_template/` to `07-Clients/<client-slug>/`.
2. Fill in the frontmatter of `CLAUDE.md`, leaving unknown fields empty, then the body.
3. Add a first line to `log.md` (how they came in, membership and start date).
4. Rebuild the indexes.

_Last updated: 14 December 2026_
