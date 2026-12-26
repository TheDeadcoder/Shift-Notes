# Team notes

- Run npm test inside packages/js or packages/mongo. Both suites passed (84 and 41 tests).
- MongoQueryParser strips the leading $ from instruction.name. Include it when reporting the original Mongo operator.
- Restored missing node_modules/eslint and node_modules/.bin/eslint links to the installed ESLint 9.34.0 so pre-commit checks run offline.
- JS eq(null) now matches missing fields. The getter returns undefined for both missing fields and explicit undefined. ne negates eq.
- Core translator.ast stays readable, writable and configurable but is non-enumerable. npm test passed in packages/core (36) and packages/js (84).
- JS regex tests global and sticky patterns on fresh copies so lastIndex never carries between checks.
- JS mod accepts all-bigint operands. Mixed numeric types and zero divisors return false. All 86 JS tests passed.
- Core buildNot wraps one child directly because optimizedCompoundCondition drops single-child wrappers.
- collectFields visits nested conditions (including $elemMatch), keeps names as stored and skips ITSELF. All 39 core tests passed.
