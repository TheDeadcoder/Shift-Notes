# Team notes

- Run npm test inside packages/js or packages/mongo. Both suites run offline.
- getValueByPath checks the current value before each lookup so primitive leaf values still work.
- MongoQueryParser strips the leading $ from instruction.name. The shared logical query validator adds it back in indexed errors.
- Run npm test in packages/core offline. translator.spec.ts covers ast access and enumeration.
- The JS getter returns undefined for missing fields. eq with null matches that value, and ne negates eq.
- JS regex resets lastIndex before each global match, including each array item.
- JS mod supports all-number or all-bigint operands. Mixed types and zero divisors return false.
- Core buildNot uses CompoundCondition directly because optimizedCompoundCondition unwraps single children.
- Core collectFields visits nested conditions such as elemMatch in first-seen order and skips ITSELF.
