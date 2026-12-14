# Credit Reports — AgroCheck

How we produce credit reports: from the email request to the finished report sent to the member, and how each report's review makes the next one better. What the report contains, what it costs and how fast we promise it are in [Services §2](../../05-Product/services.md#2-credit-reports).

## At a glance

| | |
|---|---|
| **Volume** | About 150 reports a month ([key numbers](../../CONTEXT.md#key-numbers)) |
| **How requests arrive** | By email ⚠️ To confirm the inbox (see [Services §2](../../05-Product/services.md#2-credit-reports)) |
| **Who does them** | All team members, shared: whichever team member has time picks up the next request ([Team](../../01-Company/team/README.md)) |
| **How it is done** | Claude drafts with the `credit-report` skill; a team member reviews, signs off and sends |
| **Quality rules** | [quality.md](quality.md): what the team's reviews have taught Claude |

## The process

```
Email request ──▶ Check AgroCheck database ──▶ Research ──▶ Draft report (Claude)
                                                                   │
                         Lessons into quality.md ◀── Review & sign-off (team member) ──▶ Send to member
```

1. **Receive the request.** A member emails asking for a report on a company.
2. **Check our own database**, including the Warning List and the bankruptcy list ([Database](../../05-Product/database.md)).
3. **Research** the company in public and external sources with the [`research` skill](../research/README.md). ⚠️ List which paid external databases the team uses, and in what order.
4. **Draft the report.** Company overview and history, links to other companies, payment experiences and known problems, and the credit advice with a recommended credit limit.
5. **Review and sign off.** A team member checks the draft, corrects it, signs off the advice and gives it a score with the reasons for every change (see [Review and quality](#review-and-quality)).
6. **Send it** to the member, and log it against the member's included reports.

## What a finished credit report looks like

Every credit report uses the same one-page AgroCheck layout. A demo with fictional data, for training and testing: [examples/DEMO_credit-report.pdf](examples/DEMO_credit-report.pdf). Anonymised reports that the team scored 5 are collected as [gold examples](quality.md#gold-examples).

The PDF is made by [tools/make_credit_report.py](tools/make_credit_report.py) from a JSON file shaped like [tools/demo-report.json](tools/demo-report.json). A draft carries `"label": "DRAFT – TO BE CONFIRMED"`; the label is removed at sign-off. `"demo": true` prints the red DEMO label used on the demo only.

| Section | What goes in it |
|---|---|
| **Header** | "Credit report" and the date |
| **Customer** | The member who asked for the report (e.g. *Anthos Lid*) |
| **Report costs** | How the report is paid for, e.g. *In membership* |
| **Credit limit** | **YES** or **NO**, plus the amount (e.g. *NO · €0*) |
| **Company details** | Company name, address, postcode, city, address 2, country, telephone 1 and 2, mobile, offices, social media, website (note if offline), email, VAT number (marked **VALID** or **INVALID**), registration number, date established, director(s) with role or share %, holding, employees. Use "-" when there is nothing. |
| **Annual figures** | Year, revenue, profit, net worth, working capital. Left empty when no figures are published. |
| **Notification** | The findings in plain text: registered activities, legal form and size, whether annual figures are published, negative history, ownership changes, what the address and website show, trade activity, and any links to other companies or sanction risks. |
| **Advice** | The credit advice in one or two sentences, e.g. *"We advise business on prepaid conditions only. The VAT number is currently inactive, charge VAT."* |
| **Disclaimer** | AgroCheck's standard confidentiality and liability text, unchanged. |

## What the request email should give us

To find the right company quickly, a request needs at least:

- Company name (and any trading name)
- Country
- Address, website, or registration / VAT number if the member has it

If those are missing, ask the member before starting the research.

## Review and quality

Every report Claude drafts is reviewed by the team member who signs it off. Their review is how Claude learns what a good AgroCheck report looks like.

1. **Score it.** 5 = sent as drafted, 4 = small edits, 3 = real corrections, 2 = large parts rewritten, 1 = unusable.
2. **Say why** for every change: what was wrong, and what is right. Add anything Claude should always or never do.
3. **Tell Claude**, or fill in the *Review* section of the case's `case.md` ([template](../../07-Clients/README.md#cases)). Claude also compares its draft (`report.draft.json`) with the final report using [tools/review_diff.py](tools/review_diff.py), so every change is on record even when no one mentions it.
4. **Claude turns each reason into a general lesson** in [quality.md](quality.md). A lesson becomes a rule once two different team members have raised it, or Andres, Mark or Bart approves it. Claude reads the rules before every report.

The score and lessons of every case are in `07-Clients/cases.csv`; the index script prints the average score and the share of reports sent unchanged. Once a month Andres moves stable rules into the skill and retires old ones.

## Open questions

- ⚠️ Which external databases do we use, and in what order?
- ⚠️ How is the credit limit worked out? The draft and final advice of every reviewed report (`draft_outcome` and `outcome` in `cases.csv`) will show how the team decides in practice.
- ⚠️ The report header shows agrocheck.com / info@agrocheck.com, while the rest of the workspace uses agro-check.nl / info@agro-check.nl. Which is current? (In [CURRENT.md](../../CURRENT.md#open-questions-for-the-team).)
- ⚠️ Where is each report logged, to count included reports and invoice extras? (In [CURRENT.md](../../CURRENT.md#open-questions-for-the-team).)

## Using the Claude skill

Ask Claude something like *"make a credit report for Bloemen BV in Kenya"*, or paste the member's request email. The [`credit-report` skill](../../06-Operations/ai-skills/credit-report/SKILL.md) then:

1. Pulls the company details out of the request and asks for anything missing.
2. Asks you to search the AgroCheck database (Claude has no access) and works from what you paste back.
3. Researches the company with the [`research` skill](../research/README.md): a quick check for well-known companies, full depth for new, foreign or doubtful ones.
4. Reads [quality.md](quality.md), then builds `report.json` and the PDF in our layout, marked **DRAFT** until a team member signs off, and keeps a copy of the draft.
5. Writes `case.md` with the to-check list and the draft reply email, and records the draft advice in the company's profile in [08-Companies](../../08-Companies/README.md).

Everything for one request sits in the member's folder: `07-Clients/<member>/cases/YYYY-MM-DD_credit-report_<company id>/`. When a team member signs off, tell Claude who it was, the score and the reasons for the changes; Claude updates the report, the case, the company profile and the quality rules. Tell Claude when the report is sent.

---

_Last updated: 14 December 2026_
