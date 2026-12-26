# Team notes

- Run `npm test`, `npm run lint`, and `node_modules/.bin/tsc --noEmit` from packages/js. All passed (86 tests).
- Global regex checks use a fresh RegExp so repeated calls don't share lastIndex.
- mod accepts matching number or bigint operands. Mixed types and zero divisors return false. Keep indexed operand access because shared field tests pass a scalar.

- In packages/core, npm test passed (39 tests) and node_modules/.bin/tsc --noEmit passed. npm run lint has one existing unused directive warning in ObjectQueryParser.ts:104.
- buildNot wraps its child directly because optimizedCompoundCondition unwraps single children.
- collectFields visits nested condition values such as elemMatch and skips the ITSELF placeholder.

- packages/js checks passed (84 tests, lint, tsc --noEmit). Check traversability before each lookup so primitive leaf values survive.
- packages/mongo checks passed (41 tests, lint, tsc --noEmit). MongoQueryParser strips the $ from instruction names. The shared compound validator restores it in indexed item errors.

- JS eq with null matches missing fields via an undefined getter result. ne negates eq.
- Core translator.ast stays readable, writable and configurable but is excluded from Object.keys.
- JS (84 tests) and core (36 tests) passed, as did both type checks. Core lint still warns at ObjectQueryParser.ts:104.
