# Team notes


- replaceBracketed collapses runs of ordinary spaces throughout the result, including supplied values.
- abbreviateState preserves the input for missing or unknown states.
- Both suites passed with npm run test:shared:file -- shared/src/business/utilities/{replaceBracketed,abbreviateState}.test.ts --runInBand
- getDescriptionDisplay skips whitespace-only additionalInfo, filingsAndProceedings, and additionalInfo2. Nonblank text keeps its original spacing.
- getStandaloneRemoteDocumentTitle({}) returns undefined. A string title still yields a string.
- compareStringsIgnoreCase lowercases both strings before calling compareStrings.
- generateCaseStatus returns 'Unassigned' for missing or unknown trial statuses.
- All 22 tests passed with npm run test:shared:file -- shared/src/business/utilities/{sortFunctions,generateSelectedFilterList}.test.ts --runInBand
- formatTrialNoticePhoneNumber drops a leading 1 only for 11-digit numbers. Other 11-digit inputs retain their original formatting.
- formatJudgeName strips Judge, Chief Judge, and Special Trial Judge at the start of a name.
- All 18 tests passed with npm run test:shared:file -- shared/src/business/utilities/{formatPhoneNumber,getFormattedJudgeName}.test.ts --runInBand
