# Team notes

- TypeScript folder slugs now drop Windows drive colons. The Rust implementation in crates/routa-core/src/storage/folder_slug.rs still keeps them.
- Vitest excludes the tracker tests. Offline, run `node_modules/.bin/esbuild src/client/utils/__tests__/file-changes-tracker.test.ts --bundle --platform=node | node` and check the failure count.
- Project-wide type checking reports unrelated workflow test errors. All 422 Vitest and 12 tracker tests passed.
- Tracker now reads both count formats. Core task parsing uses Acceptance Criteria as a fallback. All 423 Vitest and 12 standalone tracker tests passed.
- Offline API check passed via `(cd scripts && ../node_modules/.bin/esbuild check-api-parity.ts --platform=node --format=cjs | node)`. Project type errors also affect ACP tests.
- `countJsonlRecords` reuses `readJsonlFile`, including malformed-line warnings and loading all records into memory.
- `listJsonlFiles(dir, { recursive: true })` includes nested paths. Default listing stays shallow. All 424 Vitest tests passed.
- Numbered checklists work in both parseChecklist and hasChecklist. getChecklistProgress rounds to the nearest percent and returns 0 for empty or all-cancelled lists.
- Run checklist tests separately with `node_modules/.bin/esbuild src/client/utils/__tests__/checklist-parser.test.ts --bundle --platform=node | node`. Check the printed failure count. All 14 passed.
