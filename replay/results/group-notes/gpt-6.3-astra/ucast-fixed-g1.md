# Team notes

- Run `npm test` inside packages/js or packages/core. Both suites passed (84 JS tests).
- JS `eq` treats a getter result of undefined as missing for null queries. `ne` negates `eq`.
- The translator's `ast` remains writable and configurable but is omitted from Object.keys.
- JS regex tests global patterns on a fresh RegExp so lastIndex stays unchanged.
- JS mod supports bigint operands. Mixed number/bigint inputs and zero divisors return false.
- Core buildNot preserves its single child. optimizedCompoundCondition would unwrap it.
- Core collectFields follows compound children and nested condition values in first-seen order, skipping ITSELF. All 39 core tests passed.
- JS getValueByPath checks before each lookup so primitive leaves survive and deeper paths return undefined. All 84 JS tests passed.
- Mongo ensureIsQueryArray validates $and, $or and $nor before parsing children. The parser strips the $ prefix, so item errors restore it. All 41 Mongo tests passed.
