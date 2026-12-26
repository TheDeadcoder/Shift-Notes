# Team notes

- `getDescriptionDisplay` now ignores whitespace-only additional info, filings and proceedings, and additional info 2 values.
- `getStandaloneRemoteDocumentTitle` safely returns `undefined` for an absent title.
- Both changes have colocated regression tests; commit hooks ran Prettier and ESLint on the first commit and check staged files on the second.
- Added `compareStringsIgnoreCase` with regression coverage; implementation delegates to `compareStrings` after lowercasing.
- `generateCaseStatus` now returns `Unassigned` for unknown statuses; regression test added.
- Trial notice phone formatting now drops a leading `1` from 11-digit US numbers before formatting; regression test covers `1-202-555-0143`.
- `formatJudgeName` strips `Judge`, `Chief Judge`, and `Special Trial Judge`; colocated tests cover both new titles.
- `replaceBracketed` now collapses repeated spaces after empty placeholder replacements; regression test added.
- `abbreviateState` preserves the full input when the state name is unknown; regression test added.
