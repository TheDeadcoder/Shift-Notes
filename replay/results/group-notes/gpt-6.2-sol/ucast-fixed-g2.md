# Team notes

- `f5f2b72` makes JS `regex` checks independent of `lastIndex` for global and sticky patterns.
- `ff7f327` adds exact bigint `mod` matching. Mixed numeric types and a zero bigint divisor return false.
- `pnpm --filter @ucast/js test` passed all 86 tests. Package lint and `pnpm --filter @ucast/js exec tsc --noEmit` also passed.

- `79fdd55` exports `buildNot` from core. It always wraps its child in a unary `not` compound.
- `4548e7c` exports `collectFields` from core. It preserves first-seen field order, visits nested conditions such as `$elemMatch`, and skips the `ITSELF` sentinel.
- Core tests passed (39 total), and `tsc --noEmit` passed. Core lint passed with an existing unused-disable warning in `ObjectQueryParser.ts`.

- `8a1a6f0` makes JS dotted lookups return `undefined` when a path continues past a primitive or `null`.
- `c6eca4f` validates `$and`, `$or`, and `$nor` items before parsing child queries. Errors report the operator and zero-based index.
- JS tests (84) and Mongo tests (41) passed, along with lint and `tsc --noEmit` for both packages.

- `3023011` makes JS `eq` with `null` match null and missing fields. `ne` inherits the inverse behavior.
- `446d4d1` keeps translator `ast` directly readable and hides it from `Object.keys`.
- Both regression tests passed. JS (84 tests) and core (35 tests) passed lint and type checks, with the existing core lint warning.
