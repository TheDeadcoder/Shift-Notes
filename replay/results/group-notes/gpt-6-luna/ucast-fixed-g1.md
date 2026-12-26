# Team notes


## Recent changes
- `61ba265`: JS `eq` with a null condition matches null and missing field values; `pnpm --filter @ucast/js test` passes.
- `88231c3`: translator `ast` stays readable and is non-enumerable; `pnpm --filter @ucast/core test` passes.
- `ea40ff0`: JS regex interpreter resets `lastIndex` for repeatable global regex matches; `pnpm --filter @ucast/js test` passes.
- `0b0eab0`: JS `mod` supports bigint value/divisor/remainder triples; `pnpm --filter @ucast/js test` passes.
- `0491c69`: core exports `buildNot(condition)` and tests the single-child `not` AST wrapper.
- `aaa6b2d`: core exports `collectFields(condition)` in first-seen order; core suite passes.
- `a3d424f`: JS nested field lookup returns `undefined` when a path continues through a primitive; JS suite passes.
- `02bf780`: Mongo `$and`/`$or`/`$nor` reject null, arrays, and primitives with the operator and item index; Mongo suite passes.
