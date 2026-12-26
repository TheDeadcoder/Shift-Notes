# Team notes

- 59b66c1 fixes dotted JS lookups that continue past a primitive. The regression test also checks that a primitive at the end of a path is returned.
- d173921 validates compound Mongo query items before parsing child queries. Errors include the operator and the zero-based index.
- JS and Mongo builds passed, and 173 tests passed across core, JS, Mongo, and mongo2js. SQL is blocked in this container by a missing native sqlite3 binding and no local compiler or make.
- d8927fe makes JS `eq: null` match null and missing fields. The getter represents missing fields as `undefined`, and `ne` inherits the inverse behavior.
- 48e6468 makes translator `ast` non-enumerable while retaining direct access, writability, and configurability.
- Core and JS builds passed. All 171 tests across core, JS, Mongo, and mongo2js passed on this checkout.
- d196599 makes JS `regex` start global and sticky matches at index zero without changing the original pattern's `lastIndex`.
- 3c4e373 adds exact bigint support to JS `mod`. Mixed numeric types and a zero bigint divisor return false.
- JS lint and build passed. All 172 tests across core, JS, Mongo, and mongo2js passed.
- 1eb78ec adds and tests core `buildNot`, which preserves its input as the sole child of a `not` compound.
- 6c1473b adds and tests core `collectFields`. It visits nested condition operands, preserves first-seen field names as stored, and skips `ITSELF`.
- Core build passed. Core lint reported one existing warning in `ObjectQueryParser.ts`. All 173 tests across core, JS, Mongo, and mongo2js passed.
