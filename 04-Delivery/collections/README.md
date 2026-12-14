# Collections — delivery process

How we get a client's unpaid invoice paid: first with letters, then as a collection case. What the services are and cost: [Services → 4 and 5](../../05-Product/services.md#4-debt-collection--agrocheck-collections).

> **Status:** skeleton. Laura to complete Part 1; the collections owner to complete Part 2. Basis for a future `collection-letter` Claude skill.

## Part 1: Collection letters & reminders

**Owner:** Laura Veenstra · **Backup:** ⚠️ To add

| Step | When | What happens | Template |
|---|---|---|---|
| 1 | **Day 7** | First reminder / collection letter to the debtor | ⚠️ To add to [templates/](templates/README.md) |
| 2 | **Day 15** | Second reminder | ⚠️ To add to [templates/](templates/README.md) |
| 3 | After day 15 | We contact the debtor personally (phone / email) | — |
| 4 | Still unpaid | Propose a collection case to the client → Part 2 | — |

⚠️ Day 7 and day 15 count from: the invoice due date, or the day the client hands the invoice to us?

**What we need from the client:** debtor name and address, invoice(s), amount, due date, any correspondence or disputes. ⚠️ To confirm

**Letters included in memberships:** see [Services §1](../../05-Product/services.md#1-subscription--database-access). ⚠️ Per year or per month?

Debtors who receive a letter can read [what happens next](https://www.agro-check.nl/en/blog/debt-collection-letter-received-from-agrocheck-collections) on our website.

## Part 2: Debt collection (AgroCheck Collections)

**Owner:** ⚠️ To add · **Inbox:** collections@agro-check.nl

| # | Step | Notes |
|---|---|---|
| 1 | Quote | Free and without obligation. ⚠️ What goes into it? |
| 2 | Hand-over | Client signs the assignment and sends the invoices and documents ⚠️ To confirm |
| 3 | Check the debtor | AgroCheck database, Warning List, earlier cases |
| 4 | Written demands | ⚠️ How many, at what interval? |
| 5 | Personal contact | Phone, and field visits abroad where it helps |
| 6 | Negotiate | Full payment or a payment plan ⚠️ Who approves a plan or a discount: the client? |
| 7 | Escalate if needed | Legal steps via local partners ⚠️ To confirm. Extrajudicial collection always has our preference |
| 8 | Pay out and report | Transfer collected money minus the fee; report the result ⚠️ What do we deliver to the client? |
| 9 | Close and record | Debtor goes on the Warning List if the claim is confirmed ⚠️ To confirm. See [Warning List entries](../warning-list.md) |

**Scope:** worldwide. In the Netherlands, only claims on legal entities (not private individuals, sole traders or general partnerships).

**Fees:** No Cure = No Pay plus a fixed admin fee. ⚠️ Add the success-fee % and admin amount.

## Case files

One case folder per unpaid invoice (or set of invoices on one debtor), in the client's folder: `07-Clients/<client>/cases/YYYY-MM-DD_collection_<debtor company id>/` ([07-Clients](../../07-Clients/README.md#cases)). The folder stays the same when reminders turn into a collection case. `case.md` records the stage (`letters` or `collection case`), the invoices and amounts, and each letter sent.

Reusable letters and emails are in [templates/](templates/README.md).

## Open questions

- [ ] Letter templates (NL / EN / ES?) for [templates/](templates/README.md)
- [ ] Case tracking: where are open collection cases logged?
- [ ] Interest and collection costs: how are they calculated (Dutch statutory rates for NL debtors)?
- [ ] Partner lawyers / agencies per country

### Sources

- AgroCheck website, checked 29 November 2026: [debt collections](https://www.agro-check.nl/en/debt-collections), [letter received](https://www.agro-check.nl/en/blog/debt-collection-letter-received-from-agrocheck-collections)
- Owner input (reminder schedule), 23 November 2026

_Last updated: 14 December 2026_
