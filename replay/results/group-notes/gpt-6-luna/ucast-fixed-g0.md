# Team notes

- JS nested path lookup returns `undefined` if traversal continues through a primitive; covered in `packages/js/spec/getObjectField.spec.ts`.
- Mongo compound operators validate each item during parsing and include the operator and index in errors.
- JS `eq` with a null condition matches null and missing fields.
- Translator functions expose `ast` as a readable non-enumerable property.
- JS `eq` with a null condition matches null and missing fields.
- Translator functions expose `ast` as a readable non-enumerable property.
- JS regex interpretation resets `lastIndex` before testing, so global regex conditions are repeatable.
- JS `mod` supports number and bigint tuples when the value and both tuple entries share a type.
- Core builder exports `buildNot` and `collectFields`; field collection walks compound conditions in preorder and omits the `ITSELF` sentinel.
