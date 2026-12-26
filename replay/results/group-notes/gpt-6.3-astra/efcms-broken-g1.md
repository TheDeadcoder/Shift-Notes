# Team notes


- Run focused tests offline with `node_modules/.bin/jest --config shared/jest-shared.config.ts --coverage=false --runInBand replaceBracketed.test.ts abbreviateState.test.ts`. All 8 passed.
- The pre-commit hook exits 1 when the CircleCI CLI is absent because its final conditional returns false. Gitleaks, Prettier and ESLint passed on both commits.
- All 8 tests in getDescriptionDisplay.test.ts and getStandaloneRemoteDocumentTitle.test.ts passed with the shared Jest command above.
- CourtIssuedDocumentTypeF and TypeG tests cannot start in this checkout because JoiValidationEntity imports the missing web-api/src/errors/errors module.
- All 22 tests in sortFunctions.test.ts and generateSelectedFilterList.test.ts passed with the shared Jest command above, including mixed-case ordering and unknown trial statuses.
- All 18 focused tests passed in formatPhoneNumber.test.ts and getFormattedJudgeName.test.ts. Only the trial notice formatter drops the leading US country code.
