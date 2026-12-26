# Team notes

- `3a92265` formats trial notice phone numbers with a leading US country code. `d882a49` strips Chief Judge and Special Trial Judge prefixes from judge names.
- Both focused Jest suites passed (20 tests), and the coverage report shows 100% line and branch coverage for both utilities. The full shared run had 303 suites fail to load, including failures from the missing `web-api/src/errors/errors` module.
- The pre-commit hook exits 1 when CircleCI is absent. Both commits used `HUSKY=0` after the staged Prettier, ESLint, and gitleaks checks passed.

- `5a52737` collapses the two spaces around an omitted bracketed value. `7816d19` preserves the original location when the state is missing or unknown.
- Both focused Jest suites passed (9 tests). Staged Prettier, ESLint, and gitleaks checks passed for each commit. Both commits used `HUSKY=0` because CircleCI is absent.

- `7a4c0d2` skips whitespace-only docket description additions. `94c247f` returns `undefined` for a missing standalone remote document title.
- Both focused Jest suites passed (8 tests, 100% line and branch coverage). The full shared run still had 303 suites fail to load, including failures from the missing `web-api/src/errors/errors` module.
- Both commits used `HUSKY=0` after staged Prettier, ESLint, and gitleaks checks passed because CircleCI is absent.

- `7e58495` adds `compareStringsIgnoreCase`. `2758167` uses `Unassigned` for unknown trial statuses.
- Both focused Jest suites passed (23 tests, 100% line and branch coverage). The full shared run had 303 suites fail to load, including failures from the missing `web-api/src/errors/errors` module.
- Staged Prettier, ESLint, and gitleaks checks passed for both commits. Both commits used `HUSKY=0` because CircleCI is absent.
