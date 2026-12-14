# CLAUDE.md — AgroCheck workspace

The working knowledge base of **AgroCheck**: credit information, KYC reports and international debt collection for the flower, plant and fresh-produce trade. It records the business and is where Claude does AgroCheck work.

Read [CONTEXT.md](CONTEXT.md) (the business on one page) and [CURRENT.md](CURRENT.md) (priorities, open questions, recent changes) at the start of every session.

**Who you're working with** is in `CLAUDE.local.md`: the person using this computer, their work and how they like to work. It is local and never pushed. Follow it, and write drafts in their name and with their signature. When it is missing, run the `onboarding` skill first.

**Windows:** where a file says `python3`, use the Python command the installer reported (usually `py -3` or `python`). [REFERENCES.md](REFERENCES.md) holds shared external links and tools.

## Look it up in the dictionary

[DICTIONARY.md](DICTIONARY.md) defines AgroCheck's words and links each one to the file that explains how it works. Look a word up there, and follow its **See** link, whenever:

- a request, email or file uses a term, abbreviation, list, product or process you don't know (*Tulip ranking*, *database advice*, *AGF*);
- an everyday word may carry an AgroCheck meaning (*member*, *client*, *advice*, *pre-collection letter*);
- you are about to explain how an AgroCheck service or process works.

When the term is missing, ask the user what it means, then add it to the dictionary marked **⚠️ To confirm**.

## Where things live

| Folder | Put here |
|---|---|
| `01-Company` | Facts about the company and its people |
| `02-Marketing` | Positioning, campaigns, newsletter, blog and social posts, testimonials |
| `03-Sales` | Leads (`leads/`), proposals (`proposals/`), membership advice, the new-member process |
| `04-Delivery` | How each service is delivered: process, templates, tools |
| `05-Product` | What each service and the database are; **the single home for prices and package contents** |
| `06-Operations` | Finance, invoicing, systems, legal and policies (`legal/`), and the skills catalogue (`ai-skills/`) |
| `07-Clients` | One folder per client: profile (`CLAUDE.md`), `log.md`, and one case folder per request in `cases/` |
| `08-Companies` | One living profile per company we have checked. Search `index.csv` and `people.csv` before any work on a company, and answer "what do we know about X?" from here |
| `99-Archive` | Replaced files, renamed `YYYY-MM-DD_name.md`. History only, never a source |

## Rules

1. **Single source of truth.** Each fact lives in one owner file; everywhere else links to it. When two files disagree, the owner wins and the other gets fixed.
2. **Dictionary words.** Write with the dictionary's terms: a *member* is a paying customer, a *team member* works at AgroCheck, a *credit report* is never a *debtor report*.
3. **⚠️ To confirm** marks anything from public sources or not yet confirmed by the team, so a guess never reads as fact.
4. **Sources.** A file built from outside information ends with a short *Sources* list; links used by several files go in REFERENCES.md.
5. **Dated edits.** Update the `_Last updated:` line of every file you change that has one (skills and research files have none); log structural changes under *Recent changes* in CURRENT.md.
6. **Drafts only.** Claude drafts reports, emails and letters; a team member reviews and sends them. Credit advice and limits stay **⚠️ Draft** until a team member signs off. Each sign-off comes with a review, and its lessons go into [quality.md](04-Delivery/credit-reports/quality.md).
7. **Confidential cases.** Material about specific companies and clients stays in `07-Clients/` and `08-Companies/`, out of marketing, and is never shared between clients: a client never learns that another client checked the same company. The workspace is a **public** GitHub repo: those folders and `03-Sales/leads/` are gitignored, so name real companies, clients and people only there, and never force-add them.
8. **Plain internal writing.** Short sentences, in English unless asked otherwise, in a neutral tone.
9. **Archive, don't delete.** Retire files to `99-Archive`.

## Skills

Andres Mendivelso, the AI Architect, owns this workspace, CLAUDE.md and the skills. Changes to the folder structure, the rules or a skill are Andres's decision: propose them and let Andres approve.

Skills live in `.claude/skills/`. Each one gets a symlink and a catalogue row in [06-Operations/ai-skills](06-Operations/ai-skills/README.md), which is how the team finds and edits them. Skills installed from outside (such as `writing-for-agents`) live in `.agents/skills/`, are linked into `.claude/skills/`, and are pinned in `skills-lock.json`.

_Last updated: 14 December 2026_
