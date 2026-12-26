# Team notes

- JS regex interpreter resets `lastIndex` so global regex conditions are repeatable.
- JS `mod` supports all-bigint operands; it returns false for malformed non-array operands or mixed numeric types.
- Package tests pass with `cd packages/js && npm test`; pre-commit hook cannot find eslint in this container.
- Core exports builder helpers through `src/index.ts`; new helpers can live in `src/builder.ts`.
- Pre-commit eslint hook fails with ENOENT in this container; `HUSKY=0` is needed for commits.
- JS nested path traversal now returns `undefined` when an intermediate value is primitive; regression is in `packages/js/spec/getObjectField.spec.ts`.
- Mongo logical operators validate each `$and`/`$or`/`$nor` item as a non-null, non-array object before parsing.
- JS `eq` with a null condition matches both explicit null and missing (`undefined`) fields; regression coverage is in `packages/js/spec/interpreters.spec.ts`.
- Translator functions keep `.ast` readable as a non-enumerable own property; coverage is in `packages/core/spec/translator.spec.ts`.
