# Team notes

- Vitest excludes src/client/utils/__tests__. Run the parser tests offline with `out=$(mktemp -d) && node_modules/.bin/tsc --strict --skipLibCheck --target es2020 --module commonjs --outDir "$out" src/client/utils/__tests__/checklist-parser.test.ts && node "$out/__tests__/checklist-parser.test.js"`. Check the printed failure count.
- getChecklistProgress rounds to the nearest percent and returns 0 for empty or all-cancelled lists.
- Project-wide tsc errors matched the pre-change baseline. Offline API parity passed via `(cd scripts && ../node_modules/.bin/esbuild check-api-parity.ts --platform=node --format=cjs | node)` because tsx is unavailable.
- For tracker tests, use the parser command above with both occurrences of `checklist-parser` replaced by `file-changes-tracker` (13 passed).
- TypeScript now strips the colon from absolute Windows drive prefixes. The Rust implementation in `crates/routa-core/src/storage/folder_slug.rs` still keeps it.
- The standalone tracker suite currently reports 12 passed, including the added/removed format. Signed counts take precedence.
- Core task headings are case-insensitive. Definition of Done takes precedence over Acceptance Criteria. Run `node_modules/.bin/vitest run src/core/orchestration/__tests__/task-block-parser.test.ts`.
- countJsonlRecords uses readJsonlFile, so it loads all records into memory and warns on malformed lines.
- listJsonlFiles(dir) stays shallow. Pass { recursive: true } for sorted paths across subfolders. Run node_modules/.bin/vitest run src/core/storage/__tests__/jsonl-writer.test.ts for both helpers.
