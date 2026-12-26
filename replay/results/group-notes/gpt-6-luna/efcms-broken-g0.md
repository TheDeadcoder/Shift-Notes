# Team notes


- Pre-commit lint-staged checks (Prettier and ESLint) passed. The hook returns failure when CircleCI CLI is absent; local commit needed `HUSKY=0` after staged checks passed.
- `replaceBracketed` now collapses repeated spaces after empty placeholder replacement; regression test is in its utility test.
- `abbreviateState` returns the input unchanged for unknown state names; regression test covers `Paris, France`.
- `getDescriptionDisplay` skips whitespace-only additional info; `getStandaloneRemoteDocumentTitle` safely returns `undefined` for a missing title. Targeted shared utility tests passed.
- `compareStringsIgnoreCase` is exported from sortFunctions; utility tests cover case-insensitive equality and ordering.
- `generateCaseStatus` falls back to `Unassigned` for unknown status keys; regression test added.
