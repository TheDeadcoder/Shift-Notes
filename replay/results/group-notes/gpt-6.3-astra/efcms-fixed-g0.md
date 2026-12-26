# Team notes

- Run shared tests from the repo root with `node_modules/.bin/jest --config shared/jest-shared.config.ts --runInBand --runTestsByPath <test paths>`. The root config references a missing AWS config.
- Trial notices drop a leading 1 only for 11-digit numbers. Judge name tests check exact output for all three titles.
- `replaceBracketed` collapses repeated ordinary spaces throughout the result, including spaces in supplied values.
- `abbreviateState` preserves the original input for missing or unknown state names and existing abbreviations.
- `getDescriptionDisplay` skips whitespace-only `additionalInfo` and `additionalInfo2` and preserves nonblank text as supplied.
- `getStandaloneRemoteDocumentTitle({})` returns `undefined` when the title is omitted.
- `compareStringsIgnoreCase` lowercases both strings before calling `compareStrings`.
- `generateCaseStatus` returns `Unassigned` for both missing and unknown trial statuses.
