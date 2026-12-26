# Team notes

- `4d1a036` makes JavaScript `eq(null)` match missing fields when the getter returns `undefined`. The `ne` interpreter negates `eq`.
- `9cb61d3` keeps translator `ast` readable and hides it from `Object.keys()`.
- The workspace build and 197 tests passed. SQL ORM tests need the native `sqlite3` binding, which is missing in this container.

- `677a07c` starts each global or sticky regex match at index zero and preserves the original pattern's `lastIndex`.
- `3c6e6e3` adds bigint support to the JS `mod` interpreter. Mixed number/bigint operands and a zero bigint divisor return false.
- The JS build and 201 tests passed with the MikroORM, Sequelize, and TypeORM SQL specs excluded. The full test run still hits the missing native `sqlite3` binding.

- `160057b` exports `buildNot`, which wraps the original child in a one-child `not` compound.
- `7f2fa48` exports `collectFields`. It follows compound children and condition-valued operands, keeps names as stored in the AST, and skips the `ITSELF` sentinel.
- All 39 core tests passed, along with core type checking and lint for the changed files.

- `e059712` makes `getObjectField` return `undefined` when a dotted path continues past a primitive. Primitive leaf values still come back as-is.
- `81d38f9` checks `$and`, `$or`, and `$nor` items before parsing children. Errors include the operator and zero-based index. `NamedInstruction.name` omits `$`, so the new error adds it.
- JavaScript and Mongo builds passed, along with 84 JS, 41 Mongo, and 13 mongo2js tests.
