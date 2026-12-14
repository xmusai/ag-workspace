# Research playbook

How to search and what to look for. Where to search is in `sources.md` and `countries.md`.

## Name variants

Search every variant of every name.

- **Company:** with and without the legal form; joined, hyphenated and spaced (`Example Flowers`, `ExampleFlowers`); singular and plural; `&` / `and` / `en` / `y` / `und`; trading and brand names; every earlier name in the register history; the local-language name and transliterations (Cyrillic, Arabic, Chinese).
- **Legal forms** to strip or swap: B.V. · N.V. · GmbH · UG · Ltd · LLC · Inc · Corp · S.A. · S.A.S. · S. de R.L. · S.L. · S.L.U. · Lda · S.R.L. · Sp. z o.o. · d.o.o. · DOOEL · FZE · FZCO · FZ-LLC.
- **People:** full name; initials + surname; name order swapped; with and without middle names and accents (`Jose` / `José`); birth and married names where public.

## Search patterns

The searches that surface what a name search buries:

```
"1921 SW 68" Plantation                         the address on its own
"+1 954 555 0100" OR "954-555-0100" OR "9545550100"   every phone format
"@exampleflowers.com"                            addresses at the domain
"Example Flowers" -site:exampleflowers.com        what others say
"Example Flowers" filetype:pdf                   exhibitor lists, court papers, member lists
"Example Flowers" site:floraldaily.com OR site:freshplaza.com
```

Add a recent-dates filter for news, and search the trade-press sites directly.

## Keywords

Pair each company and person name with these, in the language of every country involved.

| Language | Fraud | Insolvency | Unpaid | Court | Warning |
|---|---|---|---|---|---|
| English | fraud, scam, fake | bankrupt, insolvency, liquidation, receivership, Chapter 7/11 | unpaid, did not pay, owes | lawsuit, judgment, complaint | warning, beware |
| Dutch | oplichting, oplichter, fraude, nep | faillissement, failliet, surseance, curator | wanbetaler, niet betaald, incasso | rechtszaak, vonnis, uitspraak, dagvaarding | waarschuwing |
| German | Betrug, Betrüger | Insolvenz, Konkurs, Pleite, Insolvenzverwalter | Zahlungsausfall, nicht bezahlt, Inkasso | Urteil, Klage | Warnung |
| Spanish | estafa, estafador, fraude | quiebra, concurso de acreedores, liquidación | impago, moroso, no pagó, cobranza | demanda, sentencia | alerta |
| Portuguese | golpe, fraude, burla | falência, insolvência, recuperação judicial | calote, dívida, não pagou | processo, sentença | alerta |
| French | arnaque, escroquerie | faillite, liquidation judiciaire, redressement | impayé, recouvrement | jugement, tribunal | alerte |
| Italian | truffa, frode | fallimento, liquidazione | insoluto, non pagato | sentenza, causa | attenzione |
| Polish | oszustwo, oszust | upadłość, likwidacja | dług, windykacja | wyrok, pozew | ostrzeżenie |
| Romanian | înșelătorie, fraudă | faliment, insolvență | datorie, neplată | sentință, proces | atenție |
| Russian / Ukrainian | мошенничество / шахрайство | банкротство / банкрутство | долг / борг | суд, решение / рішення | предупреждение |
| Turkish | dolandırıcılık | iflas, konkordato | borç, ödemedi | dava, mahkeme | uyarı |
| Arabic | احتيال، نصب | إفلاس | دين، لم يدفع | محكمة، حكم | تحذير |

## Pivots

A **pivot** is any identifier that can lead to another entity. Each new pivot gets the searches in its row; what they turn up is pivoted in turn.

| Pivot | Searches | What it exposes |
|---|---|---|
| **Person** (officer, owner, UBO, agent, signatory) | All current and past appointments (Companies House, North Data, OpenCorporates officers, national registers); insolvencies; disqualifications; sanctions and PEP; LinkedIn history; name + keywords; court records | The **phoenix**: same people, new company, after the old one went bankrupt or was struck off |
| **Company** (earlier name, parent, subsidiary, sister, same address) | Register status, insolvency, adverse media, Warning List | The trouble that sits in the sister company |
| **Address** | All companies there, now and before; Street View and its history; virtual-office and registered-agent providers | Mass-registration and recycled addresses |
| **Phone** | Every format in quotes; directories; companies that used it | Old companies behind a "new" one |
| **Email / domain** | Exact address in quotes; reverse WHOIS on the registrant; other sites on the same IP; shared analytics IDs | Sister and look-alike sites |
| **Registration / VAT / tax number** | Exact number in quotes | Invoices, tenders and documents naming it |
| **IBAN** (only when the user supplies one) | Exact number in quotes; bank country against company country | Changed or foreign bank details |
| **Photo / logo** | Reverse image search | Greenhouse, warehouse or staff photos taken from elsewhere |
| **Brand** | EUIPO eSearch, WIPO Global Brand Database, USPTO | Who owns the brand against who trades under it |

## Flags

Report every flag with its evidence. A flag is a fact, not a verdict; it is the cluster that matters, and green flags balance the picture.

**Red: company**
- Incorporated under 2 years ago, or dormant for years then suddenly active
- Recent change of directors, owners, name, address or country, especially just before large orders
- Accounts missing or overdue; share capital tiny for the order sizes involved
- Struck off, dissolved, in liquidation; VAT number invalid or recently deregistered
- Registered in a country unrelated to where it trades

**Red: impersonation**
- Name one step from a reputable company's (a letter, or "Group", "International", "Holland", "Trading" added)
- Website, email domain or address one step from the real company's
- Website imprint that differs from the register
- Claimed links to known firms that those firms do not confirm

**Red: premises and presence**
- Residential address, virtual office, PO box, or an address shared by many companies
- No cold store, warehouse or greenhouse for a trader in perishables
- Street View showing something other than what the company claims
- Webmail address; domain weeks old; template website; stock or borrowed photos; mobile number only

**Red: people**
- Officers linked to earlier bankrupt or struck-off companies, above all in the same trade (phoenix)
- Nominee directors; only a registered agent visible; officers hidden
- Officers in sanctions, PEP or adverse-media results
- The person placing orders unlinked to the company's officers

**Red: trading behaviour** (from the request or the member's experience)
- Large first orders, urgency, peak-season timing (Valentine's Day, Mother's Day, Christmas)
- Credit terms demanded at once; prepayment refused
- Payment from third parties or another country; changed bank details
- Delivery address that differs from the company's or changes late
- References that cannot be verified, or that lead back to the same people

**Green**
- Long trading history; filed accounts with healthy figures; stable officers
- Real premises matching the activity; certifications (MPS, GLOBALG.A.P.)
- Association membership, trade-fair presence, consistent press history
- Shipment records; customers and suppliers named in public
- Positive payment experiences in the AgroCheck database
