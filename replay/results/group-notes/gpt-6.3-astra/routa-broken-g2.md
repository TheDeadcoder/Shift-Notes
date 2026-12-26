# Team notes

- Vitest excludes the tracker suite. With tsx unavailable offline, run `node_modules/.bin/esbuild src/client/utils/__tests__/file-changes-tracker.test.ts --bundle --platform=node | node`.
- Task section matching is case-insensitive. Definition of Done takes priority over Acceptance Criteria.
- Repo-wide lint (10 unrelated errors) blocks pre-commit, and tsc reports unrelated errors. Both fixes passed focused checks and manual staged Gitleaks scans.
- JSONL helpers in `src/core/storage/jsonl-writer.ts` now count valid records via `readJsonlFile` and list subfolders with `listJsonlFiles(dir, { recursive: true })`. All 424 Vitest tests passed.
- Offline API parity check passed with `node_modules/.bin/esbuild scripts/check-api-parity.ts --platform=node --format=cjs | (cd scripts && node)`.
- Checklist parsing and detection support numbered items. `getChecklistProgress` rounds to the nearest percent and returns 0 for empty or all-cancelled lists.
- Run the standalone checklist tests with `node_modules/.bin/esbuild src/client/utils/__tests__/checklist-parser.test.ts --bundle --platform=node | node`. Check the summary for 0 failures since the harness exits successfully even on failure.
- TypeScript folder slugs now strip the Windows drive colon for both slash styles. Rust in `crates/routa-core/src/storage/folder_slug.rs` still keeps it.
- The tracker treats both `created` and `modified` after deletion as `modified`, retaining cumulative line counts. All 13 standalone tests passed.
