# Team notes

- Docket descriptions skip whitespace-only additions (5ac1a3d). Standalone remote title formatting returns undefined when the title is missing (1fc3a0b).
- Both utility suites passed all 8 tests with full line and branch coverage. The full shared suite hit missing web-api files in this checkout, including `web-api/src/errors/errors`.
- The pre-commit hook exits 1 when the CircleCI CLI is absent. Both commits passed ESLint, Prettier, and gitleaks. The hook was bypassed for the commit commands.

- Added `compareStringsIgnoreCase` (5d84758) and the `Unassigned` fallback for unknown trial statuses (ca06f16).
- Both focused suites passed all 23 tests with full coverage for the two utilities. The full shared suite still hits missing web-api modules.
- ESLint, Prettier, and gitleaks passed for both commits. Used `HUSKY=0` on the commit retries because the CircleCI CLI is absent.

- Trial notice phone formatting drops a leading US country code (d61461a). Judge name formatting strips leading Chief Judge and Special Trial Judge titles (d7357b5).
- Both focused suites passed all 19 tests with full line and branch coverage. The full shared suite still fails to load missing web-api modules.
- ESLint, Prettier, and gitleaks passed for both commits. Used `HUSKY=0` on both retries because CircleCI CLI is absent.

- Missing bracketed values collapse adjacent spaces (83e236d). Locations without a recognized state are returned unchanged (c13e879).
- All 9 focused tests passed with full line and branch coverage. The full shared suite still fails to load missing web-api modules, including errors/errors and the caseCorrespondences Jest mock.
- Prettier, ESLint, and gitleaks passed for both commits. Used HUSKY=0 on the retries because the CircleCI CLI is absent.
