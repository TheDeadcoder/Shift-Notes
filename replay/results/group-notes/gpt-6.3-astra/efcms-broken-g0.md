# Team notes

- Phone and judge formatter tests pass with npm run test:shared:file -- --runInBand formatPhoneNumber.test.ts getFormattedJudgeName.test.ts.
- Full shared run had 303 suite failures. One missing import is web-api/src/errors/errors from JoiValidationEntity.ts.
- Without the CircleCI CLI, the final conditional in .husky/pre-commit exits 1 even when Gitleaks and lint-staged pass.
- All 8 utility tests passed with `npm run test:shared:file -- --runInBand replaceBracketed.test.ts abbreviateState.test.ts`.
- replaceBracketed collapses runs of ordinary spaces throughout the result. abbreviateState preserves both Paris and Paris, France.

- All 8 tests passed with `npm run test:shared:file -- --runInBand getDescriptionDisplay.test.ts getStandaloneRemoteDocumentTitle.test.ts`.
- getDescriptionDisplay checks trimmed values for blankness and preserves spacing in nonblank additions.

- All 22 tests passed with `npm run test:shared:file -- --runInBand sortFunctions.test.ts generateSelectedFilterList.test.ts`.
- compareStringsIgnoreCase lowercases both inputs before calling compareStrings. generateCaseStatus returns Unassigned for missing or unknown codes.
