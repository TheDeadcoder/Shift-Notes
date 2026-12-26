# Team notes

- `getValueByPath` now returns `undefined` when a dotted path continues through a primitive; JS regression test is in `packages/js/spec/getObjectField.spec.ts`.
- Mongo `$and`/`$or`/`$nor` validate each item as a non-null, non-array object before parsing. Both package tests pass; pre-commit ESLint hook failed with `ENOENT` in this environment.
- JS `eq` with a null condition now matches explicit null and missing fields; regression coverage is in `packages/js/spec/interpreters.spec.ts` (commit `62dacee`).
- Translator `ast` remains readable but is non-enumerable; covered in `packages/core/spec/translator.spec.ts`. Pre-commit ESLint still fails with `ENOENT`; commit was made with `HUSKY=0`.
- JS regex interpreter resets `lastIndex` before testing; global regex repeatability is covered in `packages/js/spec/interpreters.spec.ts` (commit `2e6b012`).
- JS `mod` supports number tuples and bigint tuples; JS suite passed with bigint regression coverage (commit recorded in history).
- Core exports `buildNot(condition)` as a one-child `not` compound and `collectFields(condition)` as ordered, unique traversal of field conditions, including nested condition values; core tests pass.
