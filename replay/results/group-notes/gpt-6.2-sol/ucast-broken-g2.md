# Team notes

- `6f02bb8` gives global and sticky regexes a fresh matcher for each value so they always start at index zero.
- `6a802b1` adds all-bigint modulo in `@ucast/js`. A zero bigint divisor returns false. The JS suite passed all 86 tests and `tsc --noEmit` passed.
- If the commit hook cannot find ESLint, temporarily link `node_modules/eslint` to `.pnpm/node_modules/eslint` and add `$PWD/node_modules/.pnpm/node_modules/.bin` to PATH for the commit. The hook ran for both commits.
- `d367c1d` exports `buildNot` from `@ucast/core`. It wraps the original condition in a unary `not` node.
- `cb51474` exports `collectFields`. It preserves first appearance, follows condition-valued operands such as `$elemMatch`, and skips the `ITSELF` marker.
- All 39 core tests, the core TypeScript check, and both commit hooks passed.
- `af84d0f` returns `undefined` when a dotted JS lookup encounters a primitive before the last segment.
- `f835894` validates `$and`, `$or`, and `$nor` items before parsing their child queries. Errors identify the operator and zero-based index.
- All 84 JS tests and 41 Mongo tests passed, along with both package TypeScript checks and commit hooks.
- `2e7ff0c` makes JS `eq` match missing fields for a null query. `ne` still negates `eq` and therefore excludes those fields for a null query.
- `edf1eeb` makes the translator's `ast` non-enumerable while preserving direct access, writability, and configurability.
- All 84 JS tests and 35 core tests passed, along with both package TypeScript checks and commit hooks.
