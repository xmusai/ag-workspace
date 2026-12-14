# AgroCheck workspace

The working knowledge base of **AgroCheck**: credit information, KYC reports and international debt collection for the flower, plant and fresh-produce trade. It is where Claude Code does AgroCheck work: credit reports, company research, and the processes, products and rules behind them.

Start with [CLAUDE.md](CLAUDE.md) (how the workspace works), [CONTEXT.md](CONTEXT.md) (the business on one page) and [CURRENT.md](CURRENT.md) (what's happening now).

## Install

On macOS or Linux, run:

```bash
curl -fsSL https://raw.githubusercontent.com/xmusai/agrocheck-workspace/main/install.sh | bash
```

This puts the workspace in `~/AgroCheck/agrocheck-workspace`, creates the local folders for confidential work, builds the indexes, and lists anything missing. To install it somewhere else:

```bash
curl -fsSL https://raw.githubusercontent.com/xmusai/agrocheck-workspace/main/install.sh | AGROCHECK_DIR=~/work/agrocheck bash
```

Then start Claude Code in the folder:

```bash
cd ~/AgroCheck/agrocheck-workspace && claude
```

**Needs:** git, Python 3.8+ (3.10+ for credit report PDFs), [Claude Code](https://docs.claude.com/en/docs/claude-code). For credit report PDFs: `python3 -m pip install --user reportlab`. For dossier PDFs: Google Chrome.

## Update

Run the install command again. It pulls the latest skills, rules and documents and keeps your local changes and data.

To send your own changes back (for example new lessons in the [credit report quality rules](04-Delivery/credit-reports/quality.md)), commit and push them, or ask Claude to. You need write access to the repo for that: ask Andres.

## What is not in this repo

Client and company data stays on each computer and is never pushed: `07-Clients/` (client folders and cases), `08-Companies/` (company profiles and indexes), and `03-Sales/leads/` and `proposals/`. `.gitignore` keeps them out; only their READMEs and templates are tracked. Never force-add them (`git add -f`). The reason is rule 7 in [CLAUDE.md](CLAUDE.md): case material is confidential and is never shared between clients.

## What's inside

| Folder | Holds |
|---|---|
| `01-Company` … `06-Operations` | The company, marketing, sales, how each service is delivered, products and prices, operations and the [skills catalogue](06-Operations/ai-skills/README.md) |
| `07-Clients`, `08-Companies` | Templates and READMEs; the data itself is local only |
| `.claude/skills/` | Claude skills: `credit-report`, `research` |
| `.agents/skills/` | Skills installed from outside, pinned in `skills-lock.json` |
| `99-Archive` | Retired files |

Owner: Andres Mendivelso (AI Architect).

_Last updated: 14 December 2026_
