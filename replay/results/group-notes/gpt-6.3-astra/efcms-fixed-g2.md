# Team notes

- Both utility suites pass with `npm run test:shared:file -- --runInBand shared/src/business/utilities/get{DescriptionDisplay,StandaloneRemoteDocumentTitle}.test.ts` in Bash.
- CourtIssuedDocumentTypeF and TypeG suites cannot start in this checkout because JoiValidationEntity imports the missing `web-api/src/errors/errors` module.
- Run the comparator and case status suites together with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{sortFunctions,generateSelectedFilterList}.test.ts` in Bash. All 22 tests passed.
- Both formatter suites passed all 18 tests with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{formatPhoneNumber,getFormattedJudgeName}.test.ts` in Bash.
- Only `formatTrialNoticePhoneNumber` drops the leading 1 from 11-digit numbers. The general `formatPhoneNumber` keeps them unchanged.
- All 8 tests passed with `npm run test:shared:file -- --runInBand shared/src/business/utilities/{replaceBracketed,abbreviateState}.test.ts` in Bash.
- `replaceBracketed` collapses repeated ordinary spaces throughout the result, including inside supplied values.
