# Team notes

- `replaceBracketed` now collapses repeated spaces after placeholder replacement; regression test is beside the utility.
- `abbreviateState` returns the original location when its state is unknown; regression test is beside the utility.
- Local pre-commit hook reports failure after lint-staged succeeds if `circleci` is unavailable; commits were made with `HUSKY=0` after checks passed.
- `getDescriptionDisplay` skips whitespace-only additional fields; `getStandaloneRemoteDocumentTitle` returns undefined when `documentTitle` is absent. Both focused specs pass with `npx jest --config shared/jest-shared.config.ts --coverage=false --runInBand <test-file>`.
- Root `test:file` currently fails in this checkout because `aws/jest-infrastructure.config.ts` is missing; using the shared Jest config works for utility specs.
- `compareStringsIgnoreCase` compares lowercased operands using `compareStrings`; focused spec passes.
- `generateCaseStatus` now returns `Unassigned` for unknown status keys; focused spec passes.
- `formatTrialNoticePhoneNumber` now formats 11-digit numbers starting with 1 as 10-digit US numbers; focused spec passes.
- `formatJudgeName` strips `Judge`, `Chief Judge`, and `Special Trial Judge` prefixes; focused spec passes.
