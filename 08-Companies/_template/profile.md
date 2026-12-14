---
id:                   # <country>/<slug>, same as the file path
name:                 # current legal name
country:              # ISO code, upper case
status:               # active | dissolved | in liquidation | bankrupt | struck off | unknown
registration:         # number (register)
vat:                  # number (VALID / INVALID, checked YYYY-MM-DD)
incorporated:         # YYYY-MM-DD
network:              # network id(s) in networks/, if part of one
former_names: []
trading_names: []
domains: []
phones: []
emails: []
addresses: []
people:
  - Full Name | role | from YYYY-MM | to YYYY-MM or empty
related:
  - <company id, or name (country) when we hold no profile> | <link type> | <evidence>
tulip:                # last Tulip ranking seen in the database
warning_list:         # yes | no, as last seen in the database
last_checked:         # YYYY-MM-DD
---

# <Company name>

Living profile, rewritten after each case. Facts trace to the case dossiers linked under *History*. Confidential: see [08-Companies rules](../README.md#rules).

## Summary

<If part of a network, start with: **⚠️ Part of network [<name>](../networks/<id>.md): <n> companies, <m> ended bankrupt or dissolved.**>

<3–6 lines: who the company is today, what it does, who is behind it, how it has behaved in payments.>

## Flags

| | Flag | Since | Case |
|---|---|---|---|
| 🔴 | | | |
| 🟢 | | | |

## People and linked companies

<Key people with their role and dates. Linked companies with the link type and the evidence, using their ids where we hold a profile. The full chain is in the network file.>

## AgroCheck database

| Date | Result (full list, Warning List, bankruptcy list) | Case |
|---|---|---|

## History

| Date | Client | Case | Found / advised | Status |
|---|---|---|---|---|

_Last updated: <DD Month YYYY>_
