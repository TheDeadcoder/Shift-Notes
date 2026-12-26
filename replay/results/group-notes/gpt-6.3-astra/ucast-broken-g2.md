# Team notes

- Run `npm test` in `packages/js`. All 86 tests passed after cc5f3c2 and a6aa61a.
- Global regex checks use a fresh pattern per evaluation. Mixed numeric types and zero bigint divisors return false in mod.
- Restored the missing local ESLint package and executable links under node_modules from pnpm's installed copy so pre-commit checks run offline.

- Run `npm test` in `packages/core`. All 39 tests passed with buildNot (6f3daf0) and collectFields (0370343).
- collectFields visits nested condition values such as elemMatch, preserves first appearance order, and skips the internal ITSELF marker.

- 5c2c66e fixes paths through primitives in packages/js (84 tests passed). 75b82d3 validates logical query items in packages/mongo (41 tests passed).
- MongoQueryParser strips the leading $ from instruction.name. The new item error restores it and reports the zero-based index.

- e014fac makes eq null match missing fields. The JS getter also returns undefined for explicit undefined values. All 84 JS tests passed.
- 0024305 keeps translator.ast readable, writable and configurable while hiding it from Object.keys. All 36 core tests passed.
- Restored missing node_modules/eslint and node_modules/.bin/eslint links from pnpm's local eslint@9.34.0. Both commit hooks passed.
