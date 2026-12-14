# Credit report quality: what good looks like

The rules the team has taught Claude through review feedback. The `credit-report` skill reads this file before it writes a report. Every rule comes from a team member's review of a real report, and the file grows with every review.

**No company or client names in this file.** It is read for every client's cases (rule 7). Write each lesson as a general rule; the evidence stays in the cases, which list the lesson ids they produced (`lessons:` in `case.md`).

## How a lesson gets here

1. **Review.** At sign-off the team member gives a score and says what they changed and why. Claude also compares its draft with the final report (`tools/review_diff.py`). See the skill's *Sign-off and review* step.
2. **Candidate.** Claude turns each point into one general rule and adds it to *Candidates* with the next free id (`Q-001`, `Q-002`…), or adds a count to an existing candidate or rule that says the same thing.
3. **Rule.** A candidate moves to *Do* or *Avoid* when **two different team members** have raised it, or when Andres, Mark or Bart approves it. Claude makes the move and notes it under *Changes*.
4. **Conflict.** When a new point contradicts a rule or candidate, Claude does not choose between them. It adds the question to CURRENT.md → *Open questions for the team* and marks both lines ⚠️ Conflict.
5. **Into the skill.** Once a month Andres reviews this file. Rules that have held for a month and apply to every report move into the `credit-report` skill (or `research`, or the PDF script). Rules that have not come up for three months are retired to *Retired*. Keep *Do* and *Avoid* under about 30 lines together; a long list makes the reports worse, not better.

**Area** says what part of the work a rule is about: `facts` (wrong or missing information: usually a research lesson), `notification`, `advice` (the advice and the credit limit), `fields`, `tone`, `layout`.

## Do

| Id | Rule | Area | Seen | Since |
|---|---|---|---|---|
| | *None yet.* | | | |

## Avoid

| Id | Rule | Area | Seen | Since |
|---|---|---|---|---|
| | *None yet.* | | | |

## Candidates

Raised once, or by one team member only. Claude follows them where they don't conflict with a rule, but they are not yet rules.

| Id | Rule | Area | Raised by | Seen | Last seen |
|---|---|---|---|---|---|
| | *None yet.* | | | | |

## Gold examples

Anonymised reports that a team member scored **5** (sent unchanged), one for each kind of case. Claude matches their tone and density. The names, numbers and addresses are changed so that no real company can be recognised, and the case they came from is never named here.

| Kind of case | Example | Status |
|---|---|---|
| Clean YES, established company with figures | — | ⚠️ Wanted |
| NO / prepaid only | — | ⚠️ Wanted |
| Warning List or bankruptcy list hit | — | ⚠️ Wanted |
| Abroad, no published figures | — | ⚠️ Wanted |

Until these exist, use the fictional [demo report](examples/DEMO_credit-report.pdf) for the layout, and the internal reference copy of a real report in `07-Clients/_internal/reference/` for tone (internal only).

To add one: when a report scores 5 and its kind is still *Wanted*, Claude offers to make an anonymised copy of its `report.json` as `examples/gold_<kind>.json`, renders the PDF, and asks the team member who reviewed it to check that nothing in it can be traced back.

## Measuring

`python3 06-Operations/tools/build_indexes.py` prints the review summary: reports reviewed, average score, the share sent unchanged and how often the advice changed. Every case's score and lessons are in `07-Clients/cases.csv`. The goal is a rising share of reports sent unchanged.

## Changes

| Date | Change |
|---|---|
| 14/12/2026 | File created. No reviews yet. |

## Retired

| Id | Rule | Why retired | Date |
|---|---|---|---|
| | *None yet.* | | |

_Last updated: 14 December 2026_
