# Company research

Dossiers from the [`research` skill](../../06-Operations/ai-skills/research/SKILL.md): everything publicly findable about one company, the people behind it and the companies around them.

**Use it for:** checking a new or unknown customer, the research step of a [credit report](../credit-reports/README.md) or [KYC report](../kyc-reports/README.md), tracing a debtor for [collections](../collections/README.md), or backing up a Warning List entry.

**Ask Claude, for example:**
- *"Research Bloemen Trading BV in Aalsmeer — everything you can find."*
- *"Who is behind exampleflowers.com? Is it legit?"*
- *"Quick check on Fresh Export SAS, Bogotá."* (quick check = registers, sanctions, insolvency, adverse media, website; no pivot rounds)

## What you get

One case folder per request in the client's folder, `07-Clients/<client>/cases/YYYY-MM-DD_research_<company id>/` (research for AgroCheck itself goes in `07-Clients/_internal/cases/`):

| File | What's in it |
|---|---|
| `dossier.md` | Summary and key findings, then identity, people, network, addresses, online presence, trade activity, financials, legal, sanctions, red and green flags, timeline, gaps, and a to-check list |
| `sources.md` | Every source, numbered, with date checked. Each fact in the dossier points to one |
| `search-log.md` | Every search run (including those with no results), pivot rounds, blocked pages |

If the research is for a credit or KYC report, the files go in that report's case folder instead. Research done earlier as its own case stays there, and the report's `case.md` links to it.

Before researching, Claude searches [08-Companies](../../08-Companies/README.md) for everything we already know about the company and its people. Afterwards it updates the company's profile there, so each research builds on the last.

## What Claude can't do

- Search the AgroCheck database: Claude asks a team member to search it at the start.
- Use paid databases (Creditsafe, Graydon, Orbis, Blue Book, PACER…): listed under *To check by a team member*.
- Get past pages that block automated access: listed for a team member to open.

All dossiers are **internal and confidential**. Nothing is sent to a member without a team member's review.

_Last updated: 14 December 2026_
