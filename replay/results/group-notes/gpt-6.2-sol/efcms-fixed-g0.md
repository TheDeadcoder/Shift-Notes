# Team notes

- `fe8dbaa` formats 11-digit trial notice numbers with a leading 1. `4327427` strips the Chief Judge and Special Trial Judge prefixes.
- Both utility suites passed (19 tests) with 100% line and branch coverage for the two formatters. ESLint and Prettier passed.
- The full shared suite failed to load 303 suites because `web-api/src/errors/errors` is missing from this checkout.

- `9175c49` collapses spaces around a missing bracketed value. `da1feb7` preserves location text when the state is absent or unrecognized.
- Both utility suites passed with 9 tests total. ESLint and Prettier passed on all four changed files.

- `7083091` skips whitespace-only description add-ons. `a3d2a97` returns `undefined` for a missing standalone remote document title.

- All 8 targeted tests passed. ESLint and Prettier passed. Coverage hit every executable line and recorded branch in both utilities.

- The full shared run passed 440 tests across 34 suites. Another 303 suites failed to load, with the missing `web-api/src/errors/errors` module still reported.

- `239c1c9` adds `compareStringsIgnoreCase`. `1b677bf` makes unknown trial statuses display “Unassigned.”
- Both utility suites passed all 21 tests with 100% line and branch coverage. ESLint and Prettier passed.
- The full shared run passed 440 tests in 34 suites. Another 303 suites failed to load, with errors for missing `web-api/src/errors/errors` and case correspondence mocks.
