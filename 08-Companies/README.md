# 08 — Companies

**Local only:** profiles, networks and the generated CSVs are kept out of GitHub by `.gitignore`.

One living profile per company we have checked: debtors, KYC subjects, the companies behind them. Each case adds what it found, so the profile holds everything we know about a company, wherever the request came from. The client relationship and the case files themselves are in [07-Clients](../07-Clients/README.md).

**A case is a snapshot; the profile is the current picture.** The case records what we told one client on one date and is frozen once signed off. The profile is rewritten as we learn more, and its *History* links back to each case. The facts behind the profile are in the cases' dossiers.

The AgroCheck online [database](../05-Product/database.md) stays the source of Tulip rankings and the Warning List. A profile records what the database showed and when ("Tulip 5 on 23/11/2026"), and never sets a ranking itself.

## Structure

```
08-Companies/                (example names are fictional)
├── README.md
├── index.csv               generated: one line per company, every identifier
├── people.csv              generated: one line per person per company
├── shared-identifiers.csv  generated: phones, addresses, domains… used by more than one company
├── networks.csv            generated: one line per network, with how many companies ended badly
├── _template/              profile.md and network.md
├── networks/
│   └── john-doe.md         one file per network of linked companies
├── ke/
│   └── example-flowers-ltd.md
└── ec/
    └── rosas-del-sur-sa.md
```

## The company id

`<country>/<slug>`, e.g. `ke/example-flowers-ltd`. It is the file's path without `.md`.

- **Country:** ISO 3166 two-letter code of the country of registration, lower case.
- **Slug:** the legal name when we first record the company, lower case, hyphens, legal form kept.
- **The id never changes.** When a company renames, the new name goes in `name` and the old one in `former_names`. Case folders and other profiles keep pointing to the same id.
- In case folder names the `/` becomes `-`: `ke-example-flowers-ltd`.

## Networks

Scammers often close or abandon a company that owes money and carry on under a new name: a **phoenix company**. They also run several companies side by side. A **network** file collects all the companies behind the same people, so the next check on any of them shows the whole history at once.

**Create a network** when a company is linked by people, phone, address, domain or email to two or more other companies and at least one of these is true: one of them ended bankrupt, dissolved or struck off with debts; they replaced each other in time; or one copies a reputable company's name.

- **File:** `networks/<id>.md`, from `_template/network.md`. The id is the hub person (`john-doe`) or, if there is no clear person, the first company (`example-flowers-group`).
- **Members:** every company in the chain, in date order, with its dates, how it ended and its role (*first company*, *current company*, *side company*). Use the company id when we hold a profile; otherwise the name and country. A member gets a profile when it is researched itself.
- **Each member profile** gets `network: <id>` in its frontmatter and the ⚠️ line at the top of its *Summary*. Links between members go in `related` with their type (below).
- **Status** stays `suspected` until a team member confirms the network; then `confirmed`.

**Link types** for `related`, as seen from the profile's own company:

| Type | Means |
|---|---|
| `predecessor` | The other company came before this one and this one continues its business (phoenix) |
| `successor` | The other company took over after this one |
| `parent` / `subsidiary` | Ownership |
| `same person` · `same address` · `same phone` · `same domain` | Shares this with the other company, no known succession |
| `look-alike` | Uses a name or website copied from the other company |

The script shows each link in both companies' index lines, so a link only needs writing in one profile.

## Finding a company

Search before every research, credit report or KYC report. Phoenix companies come back under new names, so search on every identifier, not just the name.

1. **Search `index.csv`** (case-insensitive) for each identifier you have: name fragments (without the legal form), registration number, VAT number, domain, phone digits (the index stores digits only), street name, email.
2. **Search `people.csv`** for each person's surname.
3. **Check `shared-identifiers.csv`** for every hit's phones, addresses and domains.
4. **Read each matching profile** and the dossiers of its recent cases (the *History* table links them).
5. **If a hit is in a network**, read the network file and treat every member as a lead: the subject may be its newest company.

**Done when** every identifier has been searched and every hit is either confirmed as the subject, recorded as related, or ruled out.

**Reuse with care.** Facts from an earlier case save research time, but company status, insolvency, sanctions and the Warning List are always checked again. Other facts older than 6 months ⚠️ To confirm are checked again too.

## Updating a profile

After every case on a company, as soon as its dossier is written:

1. **No profile yet:** copy `_template/profile.md` to `<country>/<slug>.md`.
2. **Frontmatter:** add every new identifier. Keep old ones: a past name goes to `former_names`, an old address or phone stays in its list with `(until YYYY-MM)`. Set `last_checked`.
3. **Network:** if the dossier's corporate network meets the rule in [Networks](#networks), create or update the network file and set `network` on every member profile we hold.
4. **Body:** rewrite *Summary*, *Flags* and *People and linked companies* to the current picture, citing the case (`[2026-11-23 credit-report]`). Update *AgroCheck database* with the latest result.
5. **History:** add a row. When the credit advice is signed off later, update that row.
6. **Rebuild the indexes** from the workspace root:

   ```
   python3 06-Operations/tools/build_indexes.py
   ```

   Read what the script prints. Missing links are profiles to fix. *Share … but are not linked* means two companies have the same person plus a phone, address, domain or email: research the link and add it, or a network.

**Done when** every identifier and linked company in the dossier is in the frontmatter, the network file is up to date, the history row exists, and the rebuild reports no warnings for this company.

## Frontmatter format

The script reads a simple format. Keep to it:

- `key: value` on one line, starting at the first column.
- A list is the key alone, then one `  - item` per line. `[]` means an empty list.
- In `people`, `related` and a network's `members`, separate the parts with ` | `.
- A comment needs two spaces before the `#`. A single `#` is kept as text, so addresses like *Calle 10 # 5-20* stay intact.

## Rules

- **Confidential**, like the cases. Profiles name the clients who asked, so nothing here goes to marketing or to a client. A report for one client never reveals that another client checked the same company.
- **Facts only.** Every fact traces to a case dossier, and inferences are labelled as such. Credit advice belongs in the case. The profile only records what was advised.
- **People in their business role only**, as in the [research rules](../.claude/skills/research/SKILL.md#rules). How long we keep personal data is an open [GDPR question](../06-Operations/legal/README.md#policies-to-write).

_Last updated: 14 December 2026_
