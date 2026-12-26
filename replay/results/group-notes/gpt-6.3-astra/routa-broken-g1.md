# Team notes


- TypeScript folder slugs now drop Windows drive colons. Rust's crates/routa-core/src/storage/folder_slug.rs still keeps them.
- The tracker suite runs separately from Vitest. Offline, use `node_modules/.bin/esbuild src/client/utils/__tests__/file-changes-tracker.test.ts --bundle --platform=node | node` and check the printed failure count.
- Repo-wide lint and type checks have unrelated errors. With tsx unavailable, API parity passed via `node_modules/.bin/esbuild scripts/check-api-parity.ts --format=cjs | (cd scripts && node)`.
- Tracker counts now accept both formats. The standalone suite has 12 passing tests.
- Core task sections retain all lines until the next level-two heading. Definition of Done takes priority over Acceptance Criteria.
- countJsonlRecords reuses readJsonlFile, including its malformed-line warnings and full-file memory use.
- listJsonlFiles stays shallow by default. Pass { recursive: true } for sorted paths across subfolders.
- Checklist parsing accepts numbered entries like `1. [x] Done`. `getChecklistProgress` rounds to the nearest percent and returns 0 for empty or all-cancelled lists.
- Run the 14 standalone checklist tests with `node_modules/.bin/esbuild src/client/utils/__tests__/checklist-parser.test.ts --bundle --platform=node | node`. Check the printed failure count.
