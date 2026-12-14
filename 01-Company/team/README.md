# Team — AgroCheck

One file per person who works at AgroCheck: what they do, what they own, and when to go to them.

> **Status:** only names and two roles are known so far. Everything marked **⚠️ To add** needs input from the team.

## The team

| Name | Role | Main areas | Profile |
|---|---|---|---|
| Mark Weitjens | Director | Sales & new members · ⚠️ more to add | [mark-weitjens.md](mark-weitjens.md) |
| Bart Weitjens | Director | ⚠️ To add | [bart-weitjens.md](bart-weitjens.md) |
| Tessa Weitjens | ⚠️ To add | ⚠️ To add | [tessa-weitjens.md](tessa-weitjens.md) |
| Laura Veenstra | ⚠️ To add | Collection letters & reminders · Finance & invoicing · Management | [laura-veenstra.md](laura-veenstra.md) |
| Andres Mendivelso | AI Architect | AI architecture, workspace & skills | [andres-mendivelso.md](andres-mendivelso.md) |

## Who handles what

Fill in one owner and one backup per service, so it is always clear who picks up a request and who covers when they are away. Services are described in [Services](../../05-Product/services.md).

| Service | Owner | Backup |
|---|---|---|
| Subscription & database access (members, logins, database advices) | ⚠️ To add | ⚠️ To add |
| Credit reports | Whole team (shared) | — |
| KYC reports | ⚠️ To add | ⚠️ To add |
| Debt collection (AgroCheck Collections) | ⚠️ To add | ⚠️ To add |
| Collection letters & reminders | Laura Veenstra | ⚠️ To add |
| Sales & new members | Mark Weitjens | Tessa Weitjens |
| Finance & invoicing | Laura Veenstra | ⚠️ To add |
| AI workspace & skills (this workspace, its structure, CLAUDE.md, AI skills and workflows) | Andres Mendivelso | None |

**Credit reports are a shared task.** Nobody owns them: everyone in the company prepares credit reports, and whoever has the time picks up a request when one comes in. The team member who signs off a report Claude drafted also reviews it: a score and the reason for every change. That review is how Claude learns ([Review and quality](../../04-Delivery/credit-reports/README.md#review-and-quality)).

## Adding a new team member

The easiest way: install the workspace on their computer and let Claude's onboarding create the profile with them (`claude "/onboarding"`, see the [README](../../README.md#install)). By hand:

1. Create a new file in this folder named `firstname-lastname.md`.
2. Paste the block below into it and fill it in.
3. Add a row to [The team](#the-team) table above.

This folder is public on GitHub: keep phone numbers and email addresses out ("Internal: ask the team").

```markdown
# Full Name

| | |
|---|---|
| **Role** |  |
| **At AgroCheck since** |  |
| **Email** | Internal: ask the team |
| **Phone** | Internal: ask the team |
| **Languages** |  |
| **Working days / hours** |  |

## Responsibilities

- 

## Go to [first name] for

- 

**Covered by (when away):** 

**Notes:** 

---

[← Back to Team](README.md)
```

---

### Sources

- [About Us](../about-us.md) — team names and roles (originally from the FloralDaily KYC article)
- Owner input (sales ownership, shared credit reports, Laura Veenstra's areas), 23 November 2026
- Andres Mendivelso (own name and role: AI Architect), 30 November 2026

_Last updated: 14 December 2026_
