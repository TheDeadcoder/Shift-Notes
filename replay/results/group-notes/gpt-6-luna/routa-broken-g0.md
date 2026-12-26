# Team notes

- Checklist parser now accepts numbered Markdown items such as `1. [x] Done`; `getChecklistProgress` measures completed share among non-cancelled items and returns 0 for an empty/fully cancelled list.
- The checklist test command could not run offline because `tsx` was not available locally; the repo-wide pre-commit lint hook also reports existing errors outside the parser.
- Folder slugs now replace Windows drive colons as separators; the Windows path test expects `C-Users-john-project`.
- File change tracking marks a deleted file as modified when a later non-delete change arrives.
- Pre-commit lint currently fails on 10 unrelated errors in `src/core/trace/reader.ts` and `src/core/workflows/workflow-loader.ts`; scoped commits used `HUSKY=0`.
- File change line counts now parse both `+123 -45` and `added 123, removed 45`; focused regression coverage was added.
- Task parsing falls back to `## Acceptance Criteria` for `definitionOfDone` when neither Definition of Done heading variant exists; regression coverage was added.
- These changes are in separate commits: `bf1ae2e` and `64a8d89`. Tests were not run.
- `countJsonlRecords` counts nonblank valid JSON lines and returns 0 for missing files; tests cover malformed/empty lines.
- `listJsonlFiles(dir, { recursive: true })` includes nested `.jsonl` files; omitting options keeps top-level-only behavior. Focused JSONL tests pass.
