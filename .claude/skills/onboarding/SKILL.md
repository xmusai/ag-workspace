---
name: onboarding
description: Welcome a new user of the AgroCheck workspace and build their profile, so Claude knows who it is working with. Use when `CLAUDE.local.md` is missing at the start of a session (the start-up hook says so), when someone says they are new or asks how to start, and when asked to update "my profile" or who I am.
---

# Onboarding

Find out who is using this computer and how they work, then write it down twice: a **local profile** (`CLAUDE.local.md`, read at the start of every session, never pushed) and their **team profile** (`01-Company/team/<firstname-lastname>.md`, public on GitHub). It should feel like a short conversation with a colleague, about five minutes, not a form.

## Rules

- **Ask in rounds** of two or three related questions, in the order below. Use the question tool for multiple-choice questions when it is available; open questions go in plain text.
- **Ask only what is unknown.** When the person already has a team profile, show what it says and ask them to confirm or correct it; ask only about the ⚠️ To add fields and the local-profile questions.
- **Skipping is fine.** "Skip" leaves the field empty (team profile: ⚠️ To add). Never press.
- **Public versus local.** The repo is public. Phone numbers, email addresses, signatures and anything personal go only in `CLAUDE.local.md`. The team profile holds work facts only: role, responsibilities, languages, working days, cover. Its Email and Phone rows say "Internal: ask the team".
- **Updating** ("update my profile"): read `CLAUDE.local.md` and the team profile, ask what changed, and edit both. Skip the welcome.

## Steps

### 1. Welcome

Open with: **"Welcome to the AgroCheck workspace."** Then, in two or three sentences, say what it is: AgroCheck's shared knowledge base, where Claude drafts credit reports, researches companies and keeps the processes, and where a team member always reviews before anything goes out. Ask: **"Who am I talking to?"** (full name).

**Done when** you have their name. Look it up in `01-Company/team/README.md`:

- **On the team:** read their profile and say what you already know about them.
- **New team member:** say you will add them to the team page.
- **Not on the team** (e.g. an outside adviser or a trial): say you will set up a local profile only.

### 2. Their work

- Role and what they are responsible for (confirm against the team profile).
- Since when they have worked at AgroCheck.
- Which members or clients they look after, if any.
- Working days and hours, and who covers for them when they are away.

### 3. What they want from Claude

- What they will mostly use Claude for, several allowed: credit reports · company research and KYC · collection letters and collections · sales and new members · marketing (newsletter, blog, social) · finance and invoicing · the workspace and skills.
- Do they review and sign off credit reports? If yes, they are a reviewer: their reviews teach Claude ([quality rules](../../../04-Delivery/credit-reports/quality.md)).
- How familiar are they with Claude Code: first time · used it a bit · use it daily.

### 4. How to work with them

- The language to talk to them in, and the languages they write to members and debtors in (NL · EN · ES · DE · other).
- How they like answers: short and to the point · step by step with explanations.
- Their email signature for draft replies (name, title, phone, email), or "use the standard AgroCheck signature".
- Anything else Claude should know: things that annoy them, how they like drafts laid out, what they want checked twice.

**Done when** every question in steps 2–4 is answered or skipped.

### 5. Write the profiles

**Local profile.** Write `CLAUDE.local.md` at the workspace root in this shape, kept under about 30 lines, since it is read every session:

```markdown
# Who I'm working with

**<Full name>**, <role> at AgroCheck (team profile: [01-Company/team/<file>.md](01-Company/team/<file>.md)) · or "not on the AgroCheck team: <who they are>"

## Their work
- Responsible for: <…>
- Looks after: <members / clients, or "no fixed accounts">
- Uses Claude mostly for: <…>
- Credit report reviewer: yes / no

## How to work with them
- Talk to them in <language>; they write to members in <languages>.
- Answers: <short | step by step>. Claude Code experience: <first time | some | daily>: <e.g. "explain each command before running it">
- <other preferences>

## Signature for draft emails
<signature block>

_Onboarded: <DD Month YYYY> · Last updated: <DD Month YYYY>_
```

**Team profile.** For a team member, show the changes to their `01-Company/team/` file before writing them, and say that this file is public on GitHub. A new team member gets a file from the template in `01-Company/team/README.md` (*Adding a new team member*) and a row in its *The team* table. Update *Who handles what* when they named a service they own or back up. Update the `_Last updated:` line of every file changed, and add a line to the *Sources* list of `01-Company/team/README.md`: "<Name> (own profile, onboarding), <date>".

**Done when** `CLAUDE.local.md` exists, and for a team member the team profile shows every answer they gave.

### 6. Show them around

Tailor this to step 3, keep it short:

- Three example requests for what they said they will use Claude for, in their words. Good examples are in the skills catalogue, `06-Operations/ai-skills/README.md`.
- For a reviewer: how to give a review when they sign off a credit report (score 1–5 and the reason for every change; `04-Delivery/credit-reports/README.md` → *Review and quality*).
- For a first-time Claude Code user: Claude drafts and a team member sends, so nothing goes out on its own; Claude asks before running anything that changes files outside the workspace.
- Updating: run the install command from `README.md` again to get the team's latest changes.
- They can say "update my profile" at any time.

Finally, when a team profile changed: offer to commit and push it (they need write access to the GitHub repo), or tell them to ask Andres to.

**Done when** the tour is given and the person has said whether the team profile change should be pushed.
