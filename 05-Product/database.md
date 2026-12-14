# The AgroCheck database

The online database members log in to. It is the core of the membership and the main source for every credit report. **This file owns the database figures** (companies, Warning List); other files link here.

## What's in it

| | |
|---|---|
| **Companies** | 45,000+ in the horticulture industry; members have access to 35,000+ ⚠️ Confirm what the difference is |
| **Coverage** | Worldwide; about 150 countries in the country filter |
| **History** | Positive and negative payment experiences |
| **Where it lives** | [agro-check.nl/en/reports/companies](https://www.agro-check.nl/en/reports/companies) (login required) |

## The three lists

| List | What's on it | Notes |
|---|---|---|
| **All** | Every company in the database | |
| **Bankruptcies** | Latest bankruptcies of growers and traders in horticulture (mainly NL) | Called the *bankruptcy list* in our files |
| **Warning List** | 3,500+ companies that have had payment problems | Members can report doubtful debtors. We need written proof before an entry is published |

## Searching

Members can search on: company name, group, city, address, postcode, VAT number, registration number, phone, email, website, number of employees, and filter by country.

## The Tulip ranking

Every company advice carries a score from 1 to 5:

| Score | Colour | Meaning |
|---|---|---|
| 1 | Green | No problems known |
| 2 | ⚠️ | ⚠️ To add |
| 3 | ⚠️ | ⚠️ To add |
| 4 | ⚠️ | ⚠️ To add |
| 5 | Black | Negative advice: e.g. bankruptcy, fraud or large arrears |

## Database advices

A member can ask us for everything we know about a company in the database or on the Warning List. How many are included and what extras cost: [Services §1](services.md#1-subscription--database-access).

## Not available (yet)

- Monitoring / alerts when a company's status changes
- An API for members' own systems
- Claude access: Claude can't search the database, so the `credit-report` skill asks a team member to search and paste results

⚠️ Worth discussing: monitoring and an export / API are common asks from credit controllers. Read-only access for Claude would speed up the [~150 reports a month](../CONTEXT.md#key-numbers).

## Open questions

- [ ] Who built and maintains the database platform? Where is it hosted?
- [ ] How are payment experiences added: by members, by the team, from collection cases?

### Sources

- AgroCheck website, checked 29 November 2026: [home](https://www.agro-check.nl/en), [help](https://www.agro-check.nl/en/help), [about](https://www.agro-check.nl/en/about), [reports/companies](https://www.agro-check.nl/en/reports/companies)

_Last updated: 14 December 2026_
