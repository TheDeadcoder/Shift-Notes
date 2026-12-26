# Team notes

- JS eq(null) matches missing fields and explicit undefined because the getter returns undefined for both. ne negates eq.
- Core translator.ast remains readable, writable and configurable. Object.keys skips it.
- For pre-commit linting, linked node_modules/eslint and node_modules/.bin/eslint to the installed pnpm ESLint 9.34.0 copy. Both hooks passed.
- JS regex copies global patterns per test so lastIndex stays independent across calls and array items.
- JS mod supports all-number and all-bigint operands. Mixed types and zero divisors return false. The shared field tests pass a scalar condition, so avoid unconditional tuple destructuring.
- Core buildNot constructs CompoundCondition directly because optimizedCompoundCondition unwraps single children.
- Core collectFields visits nested condition values (including elemMatch), skips ITSELF and returns unique field names in first-seen order.
- JS getValueByPath checks before each lookup so primitives and null survive as final values but yield undefined if the path continues.
- Mongo $and, $or and $nor share ensureIsQueryArray. MongoQueryParser strips the leading $ from instruction.name, so indexed item errors add it back.
