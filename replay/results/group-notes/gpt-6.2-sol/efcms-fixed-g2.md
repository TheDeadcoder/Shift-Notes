# Team notes

- `e75a4d7` skips whitespace-only docket description details and preserves the original text of nonblank details.
- `0fe7b74` makes the standalone remote title formatter return `undefined` for a missing title.
- All 8 targeted Jest tests passed with 100% line and branch coverage for both utilities. The full shared suite hit missing API and client modules in this checkout, including `web-api/src/errors/errors` and `@web-client/getConstants`.

- `cbb933a` exports `compareStringsIgnoreCase`; tests cover mixed-case equality and both sort directions.
- `59ba13f` returns `Unassigned` for unknown trial statuses and adds a regression test.
- All 23 targeted tests passed with 100% line and branch coverage for both utilities. The full shared run still hit missing modules, including `web-api/src/errors/errors` and the case correspondence Jest mock.

- `955e561` formats 11-digit trial notice phone numbers with a leading US country code, dropping the `1`.
- `f5381b0` strips leading `Chief Judge` and `Special Trial Judge` titles in `formatJudgeName`.
- All 20 targeted tests passed, and both utilities reached 100% line and branch coverage. The full shared suite had 303 suite failures in this checkout and reported a missing `web-api/src/errors/errors` module.

- `ec8bec3` collapses the two spaces around an omitted bracket placeholder and adds a regression test.
- `95a4014` preserves city-only locations, unknown states, and existing abbreviations, with regression tests.
- All 9 targeted tests passed with 100% line and branch coverage for both utilities. The full shared run still had 303 suite failures with missing API and client modules, including `web-api/src/errors/errors` and `@web-client/getConstants`.
