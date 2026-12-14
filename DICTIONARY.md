# Dictionary — AgroCheck

The words we use at AgroCheck, what we mean by them, and where to read how each one works. Use these definitions in every file, report and email so everyone means the same thing.

- Terms are in alphabetical order.
- **See** links to the file that owns the details: process, prices, figures. Numbers and prices live there, not here, so they are kept up to date in one place.
- **⚠️ To confirm** marks how a word is used in this workspace so far; the team should check it.

## Adding a term

Add a row in alphabetical order: the **term** as we write it, its **meaning** in one or two plain sentences, and under **See / note** the owner file plus any word *not* to use instead. When Claude adds a term the team hasn't confirmed, it carries **⚠️ To confirm**.

## Terms

| Term | Meaning | See / note |
|---|---|---|
| **AG workspace** | The name of this workspace and its GitHub repo (`xmusai/ag-workspace`). Only the workspace is called AG; the company, its services and its reports are always *AgroCheck*. | [README](README.md) |
| **AGF** | Dutch abbreviation for *aardappelen, groente en fruit*: the fruit & vegetables (fresh produce) sector. About 20% of our clients work in it. | Also written "fresh produce" in English. |
| **AgroCheck Collections** | The name of our debt collection service. | For collection cases, not for the company as a whole. [Collections](04-Delivery/collections/README.md) |
| **AI Architect** | Andres Mendivelso's role: designing and building how AgroCheck works with AI, meaning this workspace, its structure, CLAUDE.md, the skills and workflows. | Owner of the workspace and skills. [Team](01-Company/team/README.md#who-handles-what) |
| **Bankruptcy list** | The list in the AgroCheck database of known bankruptcies in the sector. | One of three lists: All, Bankruptcies, Warning List. [Database](05-Product/database.md) |
| **Case** | One request we handle for a client: a research, credit report, KYC report or collection. One folder in the client's `cases/`, frozen once signed off. | [07-Clients → Cases](07-Clients/README.md#cases) |
| **Client** | A company that pays AgroCheck for any service: members and one-off clients (e.g. a single collection case). Every member is a client; not every client is a member. | One folder each in [07-Clients](07-Clients/README.md). A *lead* becomes a client when they buy. |
| **Client profile** | The `CLAUDE.md` in a client's folder: who they are and how to work with them. | [07-Clients](07-Clients/README.md#the-client-profile-claudemd) |
| **Collection case** | An unpaid invoice that a client hands over to AgroCheck Collections to recover. | [Collections → Part 2](04-Delivery/collections/README.md#part-2-debt-collection-agrocheck-collections) |
| **Collection letter / reminder** | A letter we send a debtor on a client's behalf asking for payment, before a collection case starts. | Day 7, day 15, then personal contact. [Collections → Part 1](04-Delivery/collections/README.md#part-1-collection-letters--reminders) |
| **Company id** | The permanent id of a company in 08-Companies: `<country>/<slug>`, e.g. `ke/example-flowers-ltd`. Never changes when the company renames. | [08-Companies](08-Companies/README.md#the-company-id) |
| **Company profile** | The living file on one company we have checked, updated after every case. The current picture; the cases are the dated records behind it. | [08-Companies](08-Companies/README.md) |
| **Credit advice** | Our recommendation in a credit report on whether, and how far, the member can give the company credit. Includes the credit limit. | Always decided by a team member. [Credit reports](04-Delivery/credit-reports/README.md) |
| **Credit limit** | The maximum amount we advise a member to have outstanding with a company at one time. | Can count toward the self-assessment limit for members insured with Atradius ⚠️ To confirm. |
| **Credit report** | An up-to-date report on one company: overview and history, related companies, payment experiences and the credit advice. | Not *debtor report* in new documents. [Credit reports](04-Delivery/credit-reports/README.md) · prices: [Services §2](05-Product/services.md#2-credit-reports) |
| **Database** | The AgroCheck online database of companies in the flower, plant and fresh-produce trade, with payment history. Members get access through their membership. | [Database](05-Product/database.md) |
| **Database advice** | A member's request for everything we know about a company already in the database or on the Warning List. | Not a credit report. Allowance: [Services §1](05-Product/services.md#1-subscription--database-access) |
| **Debtor** | A company that owes money to a client. In a credit report, the company being checked. | |
| **Debtor report** | See *credit report*. | |
| **Dossier** | The full, sourced research file on one company, its people and its network, made with the `research` skill. Internal only. | [Research](04-Delivery/research/README.md) |
| **Draft** | Anything Claude has prepared that a team member has not yet signed off. Credit reports carry the label *DRAFT – TO BE CONFIRMED* until sign-off. | [Credit reports](04-Delivery/credit-reports/README.md) |
| **Gold example** | An anonymised credit report that a team member scored 5 (sent as drafted). Claude matches its tone and density. | [Quality → Gold examples](04-Delivery/credit-reports/quality.md#gold-examples) |
| **KYC** | *Know Your Customer*: checking who a customer really is before trading with them, as the Wwft requires. | [KYC reports](04-Delivery/kyc-reports/README.md) |
| **KYC Check** | A KYC report delivered **together with** a credit report. | [Services §3](05-Product/services.md#3-kyc-reports) |
| **KYC report** | Research into a customer that gives a risk profile: payment behaviour, sanctions lists, PEPs, UBOs and pending proceedings. | [KYC reports](04-Delivery/kyc-reports/README.md) |
| **Lesson** | One general rule drawn from a review, with an id (`Q-001`). A *candidate* until two team members have raised it or Andres, Mark or Bart approves it; then a *rule*. Never names a company or client. | [Quality](04-Delivery/credit-reports/quality.md) |
| **Member** | A company with a paid AgroCheck membership (Standard, Premium or Plus). | Not a *team member*. |
| **Membership** | The annual subscription a member pays: Standard, Premium or Plus. | [Services §1](05-Product/services.md#1-subscription--database-access) · which to advise: [Choosing a membership](03-Sales/choosing-a-membership.md) |
| **Network** | All the companies behind the same people, often a chain of phoenix companies. One file per network in `08-Companies/networks/`, linked from each member's company profile. | `suspected` until a team member confirms it. [08-Companies → Networks](08-Companies/README.md#networks) |
| **No Cure = No Pay** | Our debt collection fee model: we only charge a pre-agreed fee when we collect money. A fixed admin fee always applies. | [Services §4](05-Product/services.md#4-debt-collection--agrocheck-collections) |
| **PEP** | *Politically exposed person*: someone with a prominent public role, or their family and close associates. | Checked in KYC reports and research. |
| **Phoenix company** | A new company set up by the people behind one that went bankrupt or disappeared, often to trade again with unpaid suppliers. A common fraud pattern in our trade. | Found by checking directors' earlier companies. Recorded as a *network*. [Research](04-Delivery/research/README.md) · [Networks](08-Companies/README.md#networks) |
| **Pre-collection letter** | ⚠️ To confirm: a collection letter sent before a case is handed over to collection. Included in memberships. | Check whether this is the same as a *collection letter / reminder*. |
| **Quality rules** | The *Do* and *Avoid* rules in `quality.md`, learnt from reviews. Claude reads them before every credit report. | [Quality](04-Delivery/credit-reports/quality.md) |
| **Quick check** | A short version of the research: registers, sanctions, insolvency, adverse media and the website, without following up on related people and companies. | For established companies. [Research](04-Delivery/research/README.md) |
| **Review** | What the team member who signs off a credit report gives back: a score from 1 to 5 and the reason for every change. Recorded in `case.md` and turned into lessons. | [Credit reports → Review and quality](04-Delivery/credit-reports/README.md#review-and-quality) |
| **Sign-off** | A team member confirming a draft's credit advice. Only after sign-off may a report be sent; the case is then frozen. | [Credit report skill](06-Operations/ai-skills/credit-report/SKILL.md) |
| **Skill** | Written step-by-step instructions that teach Claude how AgroCheck does one task (e.g. `credit-report`, `research`). | Owned by the AI Architect. [AI skills](06-Operations/ai-skills/README.md) |
| **Team member** | A person who works at AgroCheck, e.g. Mark, Bart, Tessa, Laura or Andres. | Not a *member* (a customer). [Team](01-Company/team/README.md) |
| **Tulip ranking** | The 1–5 score on every company advice in the database: 1 = green, no problems known; 5 = black, negative advice (e.g. bankruptcy, fraud, large arrears). | ⚠️ Add what 2, 3 and 4 mean. [Database](05-Product/database.md) |
| **UBO** | *Ultimate beneficial owner*: the person who ultimately owns or controls a company. | Checked in KYC reports and research. |
| **Warning List** | The list in the AgroCheck database of companies that have had (payment) problems. An entry needs written proof before it is published. | A hit goes at the top of a credit report. [Database](05-Product/database.md) |
| **Wwft** | The Dutch Anti-Money Laundering and Anti-Terrorist Financing Act. The reason clients need KYC. | [KYC reports](04-Delivery/kyc-reports/README.md) |

---

_Last updated: 14 December 2026_
