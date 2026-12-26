# Team notes


- `formatTrialNoticePhoneNumber` now accepts 11 digits beginning with `1`, strips the country code, then formats the US number.
- `formatJudgeName` strips `Judge`, `Chief Judge`, and `Special Trial Judge` when used as leading titles.
- Tests were added for both changes; focused Jest suites were not run. Prettier and ESLint pre-commit checks passed.

- `formatTrialNoticePhoneNumber` now accepts 11 digits beginning with `1`, strips the country code, then formats the US number.
- `formatJudgeName` strips `Judge`, `Chief Judge`, and `Special Trial Judge` when used as leading titles.
- Tests were added for both changes; focused Jest suites were not run. Prettier and ESLint pre-commit checks passed.
- `replaceBracketed` collapses repeated spaces after substitutions; test covers an empty replacement.
- `abbreviateState` returns the original location when the state name is unknown; test covers `Paris, France`.
- Commits: `e5e1131` and `3435cb1`; pre-commit Prettier and ESLint checks passed.

- `getDescriptionDisplay` ignores whitespace-only additional info fields; regression test added. Commit: `fe4a926`.
- `getStandaloneRemoteDocumentTitle` returns `undefined` when `documentTitle` is missing; regression test added. Commit: `d3740a5`. Pre-commit Prettier and ESLint passed; focused Jest invocation could not start because `/work/project/aws/jest-infrastructure.config.ts` is missing.
- Added `compareStringsIgnoreCase` and tests for case-insensitive comparison. Commit: `4d54059`.
- `generateCaseStatus` now returns `Unassigned` for unknown statuses; regression test added. Commit: `abcbe4f`.
- Pre-commit Prettier and ESLint checks passed for both commits; focused Jest tests were not run.
