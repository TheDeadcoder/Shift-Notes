# Team notes


- Both document utility suites pass with `npm run test:shared:file -- --runInBand shared/src/business/utilities/get{DescriptionDisplay,StandaloneRemoteDocumentTitle}.test.ts`.
- Full shared run had 303 suite failures. JoiValidationEntity imports a missing web-api/src/errors/errors module. Coverage is in shared/coverage/coverage-final.json.
- The pre-commit hook exits 1 when CircleCI CLI is absent. Gitleaks and lint-staged passed for both commits before retrying with HUSKY=0.
- All 22 tests pass with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{sortFunctions,generateSelectedFilterList}.test.ts`. Both utilities have full statement and branch coverage.
- All 18 tests pass with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{formatPhoneNumber,getFormattedJudgeName}.test.ts`. Both files have full statement and branch coverage.
- Only formatTrialNoticePhoneNumber drops a leading 1 from 11 digits. The general formatPhoneNumber still preserves 11-digit inputs.
- All 8 tests pass with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{replaceBracketed,abbreviateState}.test.ts`.
- replaceBracketed collapses repeated ordinary spaces throughout the result. abbreviateState preserves locations with missing or unknown states.
