# Sources by category

Every lane draws on these. Country registers, insolvency lists and courts live in `countries.md`.

- 💶 marks a paid source: add it to the dossier's to-check list unless the user says AgroCheck has access.
- When a register blocks automated access, try the browser tool, then the aggregators (OpenCorporates, North Data), and hand the primary URL to a team member.
- When a URL is dead, search for the source by name; the category still applies.

## Contents

1. Global registers and identifiers
2. Sanctions, PEPs, leaks and watchlists
3. Insolvency, courts and disputes (global and US produce-specific)
4. Adverse media and scam reports
5. Web, domain and email
6. Social media, reviews and employees
7. Address and phone
8. Industry sources (flowers, plants, fresh produce)
9. Trade data (imports, exports, shipments)

---

## 1. Global registers and identifiers

| Source | URL | Use for |
|---|---|---|
| OpenCorporates | https://opencorporates.com | 140+ jurisdictions; officers search; companies at an address. Some data behind login |
| North Data | https://www.northdata.com | DE, AT, CH, NL, BE, LU, FR, ES, PL, UK, DK, FI and more: network graphs of people and companies, history, financials. Very strong for pivots |
| GLEIF (LEI) | https://search.gleif.org | Legal Entity Identifier: exact legal name, parent and ultimate parent |
| EU VIES | https://ec.europa.eu/taxation_customs/vies/ | EU VAT number: valid / invalid, sometimes name and address |
| EU e-Justice business registers | https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-search-company-eu_en | Search across EU member-state registers (BRIS) |
| Kompass | https://www.kompass.com | Company directory, activity codes, sometimes executives |
| Dun & Bradstreet directory | https://www.dnb.com/business-directory.html | D-U-N-S presence, basic profile. 💶 full report |
| SEC EDGAR | https://www.sec.gov/edgar/search/ | US-listed parents, filings mentioning the company |
| Open Ownership register | https://register.openownership.org | Beneficial ownership where published (UK, DK, SK, others) |
| ICIJ Offshore Leaks | https://offshoreleaks.icij.org | Panama/Paradise/Pandora Papers entities and officers |
| Wikidata / Wikipedia | https://www.wikidata.org | Larger companies: identifiers, parents |
| 💶 Paid credit databases | Creditsafe, Graydon (Atradius), Bureau van Dijk Orbis, D&B, Experian, Moody's | Financials, scores, payment data, full ownership — list for a team member |

## 2. Sanctions, PEPs, leaks and watchlists

Check the company, every officer, every UBO, the registered agent, and close variants of each name.

| Source | URL | Use for |
|---|---|---|
| OpenSanctions | https://www.opensanctions.org | Aggregates 200+ sanctions, PEP and watchlists in one search. Start here |
| OFAC Sanctions List Search | https://sanctionssearch.ofac.treas.gov | US SDN and non-SDN lists |
| EU Sanctions Map | https://www.sanctionsmap.eu | EU restrictive measures |
| EU consolidated financial sanctions list | https://data.europa.eu (search "consolidated list financial sanctions") | Full EU list |
| UN Security Council consolidated list | https://main.un.org/securitycouncil/en/content/un-sc-consolidated-list | UN sanctions |
| UK sanctions list | https://search-uk-sanctions-list.service.gov.uk | UK (OFSI) |
| Dutch national terrorism sanctions list | search "nationale sanctielijst terrorisme" (government.nl) | NL |
| World Bank debarred firms | https://www.worldbank.org/en/projects-operations/procurement/debarred-firms | Debarred firms and individuals |
| Interpol red notices (public) | https://www.interpol.int/How-we-work/Notices/Red-Notices/View-Red-Notices | Wanted persons (people only, use sparingly) |
| ICIJ Offshore Leaks | https://offshoreleaks.icij.org | Offshore structures |
| OCCRP Aleph | https://aleph.occrp.org | Leaked documents, registers, court records (free account for some data) |

## 3. Insolvency, courts and disputes

| Source | URL | Use for |
|---|---|---|
| EU e-Justice insolvency registers | https://e-justice.europa.eu/topics/registers-business-insolvency-land/bankruptcy-insolvency-registers_en | Cross-EU insolvency search |
| CourtListener / RECAP | https://www.courtlistener.com | US federal (and some state) case law and dockets, free |
| PACER | https://pacer.uscourts.gov | 💶 US federal dockets; bankruptcy filings |
| USDA PACA search | https://apps.ams.usda.gov/pacasearch/ | US fresh-produce licences, **reparation complaints, sanctions, responsibly-connected persons**. Essential for any US produce company |
| USDA PACA actions & reparation decisions | https://www.ams.usda.gov/rules-regulations/paca | Published disciplinary actions and decisions |
| DRC — Fruit and Vegetable Dispute Resolution Corporation | https://fvdrc.com | Canada/US/Mexico produce disputes; member status, expelled members |
| National insolvency registers, gazettes, judgments | See `countries.md` | |

## 4. Adverse media and scam reports

| Source | Use for |
|---|---|
| Web search in English **and** every local language (playbook → keywords) | News, fraud warnings, forum posts |
| Google News / news search with date filters | Recent coverage |
| FloralDaily, FreshPlaza, HortiDaily, Fruitnet, FloraCulture International, The Packer, Produce Blue Book news | Trade-press warnings and company news |
| AgroCheck blog — https://www.agro-check.nl/en/blog | Our own published fraud warnings |
| Scamadviser — https://www.scamadviser.com | Website trust score, domain age, hosting |
| Ripoff Report — https://www.ripoffreport.com | Complaints (US-heavy, unverified — corroborate) |
| Scam warning lists of trade associations | e.g. Anthos, VGB, Royal FloraHolland notices, Blue Book "trading cautions" (search) |
| National police / fraud helpdesk warnings | e.g. NL Fraudehelpdesk (https://www.fraudehelpdesk.nl), UK Action Fraud |
| Financial regulator warning lists | NL AFM, UK FCA warning list, IOSCO I-SCAN (https://www.iosco.org/i-scan/) — for companies that also claim financial activity |

## 5. Web, domain and email

| Source | URL | Use for |
|---|---|---|
| The company website itself | — | Read every page: about, contact, imprint/Impressum, terms, privacy, product pages. Note the imprint's legal name and number — compare with the register |
| RDAP | https://rdap.org/domain/<domain> | Registration date, registrar, status, changes |
| whois.com / who.is | https://www.whois.com/whois/ | Readable WHOIS, sometimes registrant org |
| ViewDNS.info | https://viewdns.info | Reverse WHOIS, reverse IP (other sites on the same server), DNS history |
| crt.sh | https://crt.sh/?q=<domain> | TLS certificate history: when the site went live, subdomains |
| Wayback Machine | https://web.archive.org/web/*/<domain>* | What the site looked like before; earlier owners; when content appeared. Check earliest and latest captures |
| archive.today | https://archive.ph | Additional snapshots |
| BuiltWith | https://builtwith.com | Technology, shared analytics / tracking IDs (pivot to sister sites) |
| DNS / MX lookup | e.g. https://mxtoolbox.com | Whether email is set up on the domain; who hosts it |
| Reverse image search | Google Lens, TinEye (https://tineye.com), Bing Visual Search | Stock or stolen photos of greenhouses, warehouses, staff, trucks |
| Similar-name domains | Search the name with other TLDs and spellings | Look-alike domains impersonating a real company |

## 6. Social media, reviews and employees

| Source | Use for |
|---|---|
| LinkedIn (company page and people) | Employees, history, job titles, earlier employers of directors. Search via web search `site:linkedin.com "<name>"` |
| Facebook, Instagram, X, TikTok, YouTube | Activity, age of account, photos of premises and stock, customer comments |
| WhatsApp Business / Telegram | Whether the phone number has a business profile (only if visible without contacting) |
| Google Business Profile / Google Maps reviews | Reviews, photos, opening hours, "permanently closed" |
| Trustpilot — https://www.trustpilot.com | Reviews |
| BBB — https://www.bbb.org | US/Canada: complaints, rating, years in business |
| Glassdoor, Indeed, local job boards | Job ads (a real operation hires), employee reviews |
| Yelp, Yellow Pages / Gouden Gids / local directories | Listing age, address and phone consistency |

## 7. Address and phone

| Check | How |
|---|---|
| What is the address? | Google Maps + Street View (incl. history), satellite view. House, apartment, office block, warehouse, greenhouse, cold store, empty lot? |
| Virtual office / mass registration? | Search the address on its own; check OpenCorporates and North Data for how many companies share it; search Regus, "virtual office", "registered agent" providers at that address |
| Who else is there? | Companies at the same address now and in the past — pivot candidates |
| Property records | US county property appraiser sites; NL Kadaster (💶); UK Land Registry (💶). Residential vs commercial |
| Phone | Web search the number in several formats (+31 6…, 06…, with/without spaces); which companies have used it; country and type (mobile, VoIP) |
| Email | Free webmail (gmail, outlook, yahoo) vs own domain; search the exact address |

## 8. Industry sources — flowers, plants, fresh produce

| Source | Use for |
|---|---|
| Royal FloraHolland — https://www.royalfloraholland.com | Supplier/buyer presence, news, trade fair |
| Floricode — https://www.floricode.com | Industry codes and company relation data (check what is public) |
| Plantion, other auctions | Supplier / buyer presence |
| Anthos — https://www.anthos.org | Bulbs and nursery stock members, warnings |
| VGB (Dutch flower wholesale association) — https://www.vgb.nl | Members |
| Asocolflores (Colombia) — https://asocolflores.org | Member exporters |
| Expoflores (Ecuador) — https://expoflores.com | Member exporters |
| Kenya Flower Council — https://kenyaflowercouncil.org | Members, certified growers |
| Ethiopian Horticulture Producer Exporters Association (EHPEA) | Members |
| Union Fleurs — https://www.unionfleurs.org | International flower trade association |
| Society of American Florists, Wholesale Florist & Florist Supplier Association (WF&FSA) | US members |
| Blue Book Services — https://www.producebluebook.com | 💶 Produce (and floral) trade ratings, pay descriptions; some public listings |
| Trade fair exhibitor lists | IFTF (Vijfhuizen), Royal FloraHolland Trade Fair (Aalsmeer), IPM Essen, Proflora (Colombia), Flor Ecuador, Fruit Logistica (Berlin), Fruit Attraction (Madrid), Macfrut. Search "exhibitor list <fair> <year>" |
| Certification databases | MPS (https://www.my-mps.com), GLOBALG.A.P. (https://www.globalgap.org — database search), Fairtrade, Rainforest Alliance. A certified grower is a real grower |
| Trade press | FloralDaily, FreshPlaza, HortiDaily, Fruitnet, FloraCulture International, Vakblad voor de Bloemisterij, The Packer, Produce News |

## 9. Trade data — imports, exports, shipments

| Source | URL | Use for |
|---|---|---|
| ImportYeti | https://www.importyeti.com | Free US bill-of-lading data: suppliers, shipment counts, dates (sea freight; flowers are mostly air freight, so absence means little for flowers but a lot for produce) |
| Volza | https://www.volza.com | 💶/teaser: import-export records many countries (strong for Latin America, India) |
| Panjiva (S&P) | https://panjiva.com | 💶 shipment records |
| Trade registers of exporters | e.g. Colombia/Ecuador export statistics, ProColombia / Pro Ecuador directories | Confirms an exporter actually exports |
| Customs / EORI validation (EU) | https://ec.europa.eu/taxation_customs/dds2/eos/eori_validation.jsp | Whether the company has an EORI number (needed to import into the EU) |
| Phytosanitary / plant passport registers | NL: NVWA / Naktuinbouw; UK: Plant Health Portal; EU national plant-health registers | Registered importers/exporters of plants |
