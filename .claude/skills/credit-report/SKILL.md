---
name: credit-report
description: Prepare an AgroCheck credit report with credit advice, as a PDF in the AgroCheck layout plus a draft reply to the member, and learn from the team's review of it. Use when asked for a credit report or credit limit on a company (members also say "debtor report"); when a member's request email is pasted; and when a team member signs off, corrects or gives feedback on a credit report.
---

# Credit report

Turn a member's request into a **draft** credit report: request → AgroCheck database → research → report PDF → reply. A team member signs off the advice and sends it. Their **review** of every report teaches the next one: the lessons live in `04-Delivery/credit-reports/quality.md`.

## Case folder

`07-Clients/<client>/cases/YYYY-MM-DD_credit-report_<cc>-<company-slug>/` holds everything for one request: `case.md`, `report.draft.json`, `report.json` and the PDF. Naming, the company id and `case.md`: [07-Clients](../../../07-Clients/README.md#cases).

## Steps

### 1. Read the request

Pull out the requesting member (company and contact), the company to check (name, trading name, country, address, website, registration and VAT number), and anything specific the member asks (e.g. a limit for a given order size).

Open the member's folder in `07-Clients/` and read its `CLAUDE.md`: it says how to work with this member. When the member has no folder yet, create one from `07-Clients/_template/` with what the request shows, and list the empty fields for the user.

**Done when** the company can be identified without guessing and the member's folder exists. With no country, or a common name with several matches, list what is missing and draft a short question back to the member.

### 2. Check the AgroCheck database

Claude has no access to the database. Ask the user to search the full list, the Warning List and the bankruptcy list, naming exactly what to search: name variants, earlier names, owners' names, address, phone.

**Done when** the result is in hand. A Warning List or bankruptcy hit goes at the very top of the notification and usually decides the advice; recorded payment history is the main source for payment experiences.

### 3. Research

Run the `research` skill in this case folder, passing on the database result. It searches `08-Companies` for what we already know and updates the company profile at the end. Depth:

- **Quick check** for an established company with a long, clean record in our database.
- **Full** for a new company, one unknown to us, one abroad, or one where anything looks off.

Read the `facts` rules in `quality.md` first and pass them on: they are what earlier reviews found missing.

**Done when** the dossier exists. Its to-check list carries over to `case.md`.

### 4. Build the report

Read `04-Delivery/credit-reports/quality.md` first: every rule under *Do* and *Avoid* applies, candidates apply where they don't conflict, and the gold examples set the tone and density.

Write `report.json` in the shape of `04-Delivery/credit-reports/tools/demo-report.json`: same keys, same field names.

- **Fields:** fill from the dossier; use `"-"` for an empty field. VAT number as `{"value": …, "status": "VALID" | "INVALID"}`, checked in VIES for EU companies.
- **Annual figures:** leave the list empty when none are published, and say so in the notification.
- **Notification:** one plain, factual paragraph: registered activities, legal form and size, whether figures are published, negative history, ownership and director changes with dates, what the address is, whether the website is live, visible trade activity, links to other companies, sanction risks. Open a warning with `<b>Attention:</b>`.
- **Advice:** one or two sentences, plus practical points (e.g. "The VAT number is currently inactive, charge VAT.").
- **Draft label:** set `"label": "DRAFT – TO BE CONFIRMED"` and leave out `"demo"`. The credit limit and advice are AgroCheck's judgement; the label stays until a team member has signed off.
- **Language:** English. When the member wrote in another language, ask which to use.

Keep it neutral: members share these reports with their bank or credit insurer.

Generate the PDF from the tools folder:

```
python3 make_credit_report.py <case folder>/report.json <case folder>/credit-report_<company-slug>.pdf
```

It needs `reportlab` (Python 3.10+, or reportlab 4.0 on 3.9). When it is missing, ask before installing it.

Then copy `report.json` to `report.draft.json`. That copy is Claude's draft as it was handed over and is never edited: the review compares against it.

**Done when** the PDF renders, every field traces to the dossier or the database result, every *Do* and *Avoid* rule is met, and `report.draft.json` exists.

### 5. Write the case notes

`case.md`, internal only: the frontmatter (`status: draft`, `outcome` and `draft_outcome` both set to the advised limit), a link to the dossier, a **To check before sending** checklist (the dossier's open items, the customer and report-costs fields if unknown, the sign-off step), and an empty **Review** section from the [case template](../../../07-Clients/README.md#cases).

Add the draft advice to the case's row in the company profile's *History*, marked ⚠️ Draft, and rebuild the indexes (`python3 06-Operations/tools/build_indexes.py`).

**Done when** `case.md` has the frontmatter, the checklist and the empty Review section, and the profile shows the draft advice.

### 6. Draft the reply

A short email to the member with the PDF attached, at the end of `case.md`, left for a team member to review and send. Use the template in `04-Delivery/credit-reports/templates/` when there is one. Remind the user to log the report against the member's included reports (package contents: `05-Product/services.md` §1).

**Done when** the PDF, `case.md` and the draft reply exist. Tell the user that the reviewer's score and comments are needed at sign-off.

## Sign-off and review

When the user says a team member signed off (with or without changes), or passes on a team member's feedback:

1. **Collect the review.** Ask for whatever is missing, in one message:
   - who reviewed it;
   - a score from 1 to 5: 5 = sent as drafted, 4 = small edits, 3 = real corrections, 2 = large parts rewritten, 1 = unusable;
   - for each change, what was wrong and why;
   - anything Claude should always or never do.

   The reviewer may also have filled in the Review section of `case.md` directly; read it first.
2. **Apply the changes** to `report.json`, delete the `label` line, and regenerate the PDF.
3. **Compare.** Run `python3 04-Delivery/credit-reports/tools/review_diff.py <case folder>` and paste its output under *Review → Changes* in `case.md`, next to the reviewer's reasons. A change with no reason given: ask for it, or note "no reason given".
4. **Record.** In the frontmatter set `status: signed-off`, `signed_off_by`, the final `outcome` (keep `draft_outcome` as it was), `review_score`, and `lessons` (filled in step 5).
5. **Learn.** Follow *How a lesson gets here* in `quality.md`: turn each reason into one general rule with no company or client name, match it against the rules and candidates already there (add to *Seen* and *Raised by* when it says the same thing), add new ones as candidates, promote, or flag a conflict. List the lesson ids in the case's `lessons:`. A score of 5 on a kind of case still *Wanted* in the gold examples: offer to add an anonymised copy.
6. **Update the profile and indexes.** In the company profile's *History*, replace ⚠️ Draft with the final advice. Rebuild the indexes; fix every review warning they print.

**Done when** `case.md` has the score, the changes with their reasons and the lesson ids; `quality.md` shows every lesson and has a line under *Changes* for any promotion; and the indexes rebuild without review warnings. Tell the user which lessons are new and which were promoted.

When the user says the report was sent, set `status: sent`. From then on the case is frozen. Later feedback on it still goes into `quality.md`.
