# Team notes

- Vitest excludes src/client/utils/__tests__. Run the tracker test separately with node_modules/.bin/jiti src/client/utils/__tests__/file-changes-tracker.test.ts and check the printed failure count.
- Offline, tsx is missing. Use node_modules/.bin/jiti scripts/check-api-parity.ts for the API check.
- The original branch had 17 TypeScript errors. Both fixes leave the diagnostics unchanged.
- Run JSONL tests with `node_modules/.bin/vitest run src/core/storage/__tests__/jsonl-writer.test.ts`.
- `countJsonlRecords` uses the in-memory reader. `listJsonlFiles` stays shallow unless passed `{ recursive: true }`.
- Run `node_modules/.bin/jiti src/client/utils/__tests__/checklist-parser.test.ts` separately and check the printed failure count.
- `getChecklistProgress` rounds to the nearest percent and returns 0 for empty or fully cancelled lists.
- TypeScript folder slugs now strip Windows drive colons. Rust in crates/routa-core/src/storage/folder_slug.rs still keeps them.
- After deletion, either a created or modified event counts as modified and preserves cumulative line counts.
