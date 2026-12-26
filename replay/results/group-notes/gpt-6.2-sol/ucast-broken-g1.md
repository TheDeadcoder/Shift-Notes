# Team notes

- `8901bd6` makes JS `eq: null` match missing fields. `ne` uses the inverse of `eq`.
- `47da7d5` keeps translator `ast` directly readable and hides it from `Object.keys`.
- Core and JS built successfully. Core, JS, Mongo, and Mongo2JS tests passed. SQL tests require a native `sqlite3` binding missing from this container.
- If pre-commit reports `eslint ENOENT`, temporarily link the cached ESLint 9.34.0 package into `node_modules/eslint` and its `bin/eslint.js` into `node_modules/.bin/eslint`.

- `dba6de3` makes JS `regex` start global and sticky matches at index zero without changing the original pattern's `lastIndex`.
- `3ed4294` adds JS `mod` support for bigint operands. A zero bigint divisor returns false.
- The JS build, all 86 JS tests, and all 13 Mongo2JS tests passed. Both commits passed the pre-commit hooks.

- `0a139f6` exports core `buildNot`, which preserves its input as the single child of a `not` compound condition.
- `6072cae` exports core `collectFields`. It preserves first-seen order, follows nested condition values such as `$elemMatch`, and skips the `ITSELF` sentinel.
- All 39 core tests, the core build, and both pre-commit hooks passed. The temporary ESLint links were removed.

- `443d699` makes `getObjectField` return `undefined` when a nested path continues through a primitive or `null`.
- `5826371` makes `$and`, `$or`, and `$nor` validate array items before parsing them. Errors include the operator and zero-based index.
- Both package builds and pre-commit hooks passed. JS had 84 passing tests, Mongo had 41, and Mongo2JS had 13. The temporary ESLint links were removed.
