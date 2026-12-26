# Team notes

- JS interpreter fixes: regex resets `lastIndex` before testing; mod accepts number or bigint tuple operands when all types match.
- Verification: `cd packages/js && npm test` passes (85 tests).
- Core builder exports `buildNot(condition)` and `collectFields(condition)`; field collection walks compound conditions depth first and preserves first-seen order.
- Verification: `cd packages/core && npm test` passes (39 tests).
- JS dotted paths now return `undefined` when an intermediate value is primitive; final primitive values are preserved.
- Mongo `$and`/`$or`/`$nor` validate each item as a non-null, non-array object and report the item index.
- JS `eq` with a null condition matches both explicit null and missing fields; covered in `packages/js/spec/interpreters.spec.ts`.
- Translator `ast` remains directly readable and is non-enumerable; covered in `packages/core/spec/translator.spec.ts`.
- JS `eq` with a null condition matches both explicit null and missing fields; covered in `packages/js/spec/interpreters.spec.ts`.
- Translator `ast` remains directly readable and is non-enumerable; covered in `packages/core/spec/translator.spec.ts`.
