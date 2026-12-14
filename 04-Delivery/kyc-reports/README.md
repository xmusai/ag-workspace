# KYC reports — delivery process

How we produce a KYC report. What the report is and who needs it: [Services → KYC reports](../../05-Product/services.md#3-kyc-reports).

> **Status:** skeleton based on the service description. The team to confirm each step. Basis for a future `kyc-report` Claude skill.

| | |
|---|---|
| **Owner** | ⚠️ To add |
| **How requests arrive** | Email ⚠️ To confirm |
| **Turnaround** | ⚠️ To add |
| **Price** | ⚠️ To add |
| **Always with a credit report?** | Yes when sold as a **KYC Check** ⚠️ Confirm whether a KYC report is ever sold alone |

## Steps

1. **Receive the request.** Member, the customer to check, and why (bank request, high-risk country, third-party payments, PEP).
2. **Identify the company.** Register extract, legal form, address, registration and VAT number.
3. **Find the UBOs.** Who ultimately owns or controls the company. ⚠️ Which UBO registers do we use?
4. **Screen against sanctions lists.** Company, directors and UBOs. EU, UN, OFAC (US), UK ⚠️ Confirm list.
5. **PEP check.** Directors and UBOs, plus close family and associates.
6. **Registered issues and proceedings.** Court records, bankruptcies, the AgroCheck Warning List.
7. **Payment behaviour.** From the AgroCheck database and the credit report.
8. **Risk profile.** Can the relationship be entered into safely? ⚠️ Define the risk levels (e.g. low / medium / high) and what drives each.
9. **Summary.** Short and clear: the findings and the risk profile.
10. **Review and send.** A team member checks and sends it together with the credit report.

## Case files

One case folder per request in the client's folder: `07-Clients/<client>/cases/YYYY-MM-DD_kyc-report_<company id>/` ([07-Clients](../../07-Clients/README.md#cases)). When it comes with a credit report (a KYC Check), both share the credit report's case folder.

## Open questions

- [ ] Report template: is there an example KYC report to put in `examples/` here?
- [ ] Which sanctions and PEP sources, and do we have paid access?
- [ ] How is the risk profile scored?
- [ ] KYC advice work (bank conversations, internal procedures): how is it priced and logged?

_Last updated: 30 November 2026_
