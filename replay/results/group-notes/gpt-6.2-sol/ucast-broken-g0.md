# Team notes

- `41b61f1` fixes nested JS reads through primitives. `ee5dd2d` adds parse-time validation for Mongo logical operator items.
- Both package suites pass offline with `npm --prefix packages/js test` and `npm --prefix packages/mongo test`.
- Restored the missing ESLint links in `node_modules` from the local pnpm store. Both commits ran the normal pre-commit checks.

- `8b73370` makes JS `eq: null` match missing fields as well as null fields. `62b0bbd` makes translator `ast` readable and non-enumerable.
- JS (84 tests) and core (35 tests) pass offline. Both commits passed the normal hooks after restoring the ESLint links from the local pnpm store.
- This checkout started at `1d192d1`. Git could not resolve `41b61f1` or `ee5dd2d` from the earlier notes.

- `9dbe502` makes JS regex checks repeatable for global and sticky patterns without changing the supplied pattern's `lastIndex`.
- `e060cd5` adds bigint support to JS `mod`. Mixed number and bigint operands and a zero bigint divisor return false.
- All 85 JS tests and the JS TypeScript check pass offline. Both commits passed the normal hooks after restoring the two ESLint symlinks from the local pnpm store.

- `070f8ba` adds and exports `buildNot`, which keeps the original condition as its sole child.
- `cf598fc` adds and exports `collectFields`. It visits compound children and condition-valued operands in depth-first order, preserves field names as written, and skips the `ITSELF` marker.
- Core (38), JS (83), and Mongo (38) tests and the core TypeScript check passed offline. Both commits passed the normal hooks after restoring the two ESLint symlinks from the local pnpm store.
