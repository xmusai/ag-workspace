# AI Skills — AgroCheck

Skills are written instructions that teach Claude how AgroCheck does a task, step by step. When you ask Claude for that task, it picks up the matching skill automatically and follows it.

**Owner:** Andres Mendivelso (AI Architect). Ask Andres before adding, changing or retiring a skill.

## Our skills

| Skill | What it does | Ask Claude for example | Related |
|---|---|---|---|
| [research](research/SKILL.md) | Exhaustive public research on one company, its people and its network: registers in every country, directors' other companies, insolvency, courts, sanctions, adverse media, website/domain history, address, social media, trade activity. Starts from what 08-Companies already knows, pivots on every new name, address and phone until nothing new turns up, saves a sourced dossier in the client's case folder and updates the company profile. | *"Research Bloemen Trading BV, Aalsmeer — everything you can find"* | [Research](../../04-Delivery/research/README.md) |
| [writing-for-agents](writing-for-agents/SKILL.md) | Guidance for writing anything Claude reads: skills and CLAUDE.md. Used when creating or editing a skill. Installed from outside (`.agents/skills/`). | *"Use writing-for-agents to tighten the credit-report skill"* | — |
| [onboarding](onboarding/SKILL.md) | Welcomes a new user ("Welcome to the AgroCheck workspace, who am I talking to?"), asks about their role, accounts, what they want Claude for, languages, answer style and email signature, then writes their local profile (`CLAUDE.local.md`, never pushed) and updates their public team profile after showing the change. Ends with a short tour tailored to their work. Starts on its own on a computer without a profile (start-up hook in `.claude/settings.json`). | *"Update my profile"* · `claude "/onboarding"` | [Team](../../01-Company/team/README.md) |
| [credit-report](credit-report/SKILL.md) | Takes a member's request through the credit report process: AgroCheck database check, research (via `research`, quick or full), the report as a PDF in our layout, `case.md` with checks and a draft reply, saved in the member's folder in 07-Clients. Reads the team's [quality rules](../../04-Delivery/credit-reports/quality.md) first. A team member signs off, scores it and says why they changed what they changed; Claude turns that review into lessons for the next report, then updates the case and the company profile. | *"Make a credit report for Example Flowers Ltd, Nairobi"* | [Credit Reports](../../04-Delivery/credit-reports/README.md) |

## How this folder works

- Claude reads skills from `.claude/skills/` (a hidden folder). Each skill here is a **link** to its folder there, so you can open and edit it from this folder like any other file. Changes take effect straight away.
- One skill = one folder with a `SKILL.md` file. The top of the file holds the skill's `name` and a `description`, which tells Claude when to use it. The rest is the step-by-step instructions.
- Skills use the terms in the [Dictionary](../../DICTIONARY.md). Keep them consistent.

## Adding a new skill

1. Ask Claude: *"Create a skill for <task>"*, and describe how the team does it today.
2. Claude creates the skill in `.claude/skills/<skill-name>/SKILL.md`, following `writing-for-agents`, and adds a link and a row here.
3. Try it on a real case and fix the instructions where the result isn't right.

## How skills learn from the team

The `credit-report` skill collects a review at every sign-off and keeps the lessons in [quality.md](../../04-Delivery/credit-reports/quality.md). Once a month Andres reviews that file: stable rules move into the skill itself, old ones are retired. The same pattern can be added to other skills (KYC reports, collection letters) once they exist.

## Ideas for next skills

- `collection-letter` — write the day-7 and day-15 reminders for a member's unpaid invoice
- `kyc-report` — the KYC report and risk profile (sanctions, PEPs, UBOs)
- `new-member` — the follow-up steps for a new client or member (owner: Mark Weitjens)

_Last updated: 14 December 2026_
