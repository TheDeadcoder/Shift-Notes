# Team notes


- Numbered checklists use a period (1. [x] Done). Progress rounds to the nearest percent and returns 0 for empty or all-cancelled lists.
- Vitest excludes the parser suite. Run node_modules/.bin/jiti src/client/utils/__tests__/checklist-parser.test.ts and check the failure count. The same runner works for scripts/check-api-parity.ts offline.
- The original checkout has TypeScript and lint errors outside the parser. Repo-wide lint blocks the pre-commit hook.
- Vitest excludes the tracker suite. Run node_modules/.bin/jiti src/client/utils/__tests__/file-changes-tracker.test.ts and check the failure count.
- TypeScript folder slugs now drop Windows drive colons. Rust's crates/routa-core/src/storage/folder_slug.rs still keeps them.
- The tracker accepts both "+123 -45" and "added 123, removed 45". Signed counts take priority.
- Core task headings are case-insensitive. Definition of Done takes priority over Acceptance Criteria. Vitest includes src/core/orchestration/__tests__/task-block-parser.test.ts.
- countJsonlRecords uses readJsonlFile, so it loads the file into memory and warns on malformed lines. Missing files count as zero.
- listJsonlFiles stays shallow by default. Pass { recursive: true } for sorted paths across subfolders. Vitest includes src/core/storage/__tests__/jsonl-writer.test.ts.
