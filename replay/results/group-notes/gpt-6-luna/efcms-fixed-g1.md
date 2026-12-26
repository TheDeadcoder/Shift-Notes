# Team notes


- `replaceBracketed` collapses repeated interior spaces after substitutions.
- `abbreviateState` preserves the original location when it cannot resolve the state.
- `getDescriptionDisplay` skips whitespace-only additional info fields.
- `getStandaloneRemoteDocumentTitle` returns `undefined` when no title is provided.
- `compareStringsIgnoreCase` lowercases both strings, then uses `compareStrings`.
- `generateCaseStatus` falls back to `Unassigned` for unknown status keys.
- `formatTrialNoticePhoneNumber` strips a leading US country code `1` from 11-digit input before formatting.
- `formatJudgeName` removes `Judge`, `Chief Judge`, and `Special Trial Judge` prefixes.
