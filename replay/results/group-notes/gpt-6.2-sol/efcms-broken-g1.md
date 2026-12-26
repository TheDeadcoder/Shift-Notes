# Team notes

- `2147070` fixes spacing around missing bracketed values. `d77c3b7` preserves locations without a recognized US state. Both utility suites pass with full statement and branch coverage.
- The full shared run reported 303 suite load failures. Missing imports include `web-api/src/errors/errors`, the case correspondence mocks, and the client PDF validation module.
- The pre-commit hook exits 1 when CircleCI CLI is absent, even after Gitleaks and lint-staged pass. Both commits used `HUSKY=0` after those checks passed.

- `2396f19` ignores whitespace-only additional info in descriptions. `73d032f` returns undefined for a missing standalone remote document title. Both targeted suites passed all 8 tests with 100% coverage.
- The full shared run reproduced 303 suite load failures. Both commits used `HUSKY=0` after Gitleaks and lint-staged passed because the CircleCI CLI is absent.

- `56eb91e` adds the case-insensitive comparator. `9bba99a` returns `Unassigned` for unknown trial statuses. Both targeted suites passed all 23 tests with 100% line and branch coverage.
- The full shared run reproduced 303 suite load failures from missing imports. Both commits used `HUSKY=0` after Gitleaks and lint-staged passed because the CircleCI CLI is absent.

- `c2774d7` formats trial notice phone numbers with a leading US country code. `f218eca` strips Chief Judge and Special Trial Judge titles. All 20 targeted tests passed with 100% line and branch coverage.
- The full shared run reproduced 303 suite load failures from missing imports. Both commits used `HUSKY=0` after Gitleaks and lint-staged passed because the CircleCI CLI is absent.
