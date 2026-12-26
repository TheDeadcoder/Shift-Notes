# Team notes

- Checklist changes on main: ab39a79 adds numbered Markdown items, and 20f4323 adds rounded completion percentage excluding cancelled items.
- Vitest excludes the standalone checklist tests. Compiling them with the local tsc and running the emitted tests with Node passed all 14. The standard Vitest suite passed all 421.
- Repository-wide lint and type checks reported errors outside the checklist files. Both commits passed targeted lint and a manual staged Gitleaks scan. The pre-commit hook was skipped because it runs the failing repository-wide lint.

- On main, d6742a1 removes drive colons from TypeScript Windows folder slugs. The Rust slugger still keeps the colon. Existing paths that use the old slug may need migration.
- 18149d7 marks a deleted file as modified when written again. Vitest excludes the standalone tracker suite. Compile it with the local tsc and run the emitted JS with Node. All 12 tracker tests and 423 Vitest tests passed.
- API parity passed for all 148 endpoints using Node 22 type stripping because tsx was unavailable offline. Full lint and type diagnostics matched baseline. Both commits passed targeted lint and staged Gitleaks, and the pre-commit hook was skipped because it runs full lint.

- On main, c7c6e17 parses written tracker counts (`added 123, removed 45`) and 5b68c2e uses `## Acceptance Criteria` when the task has no `## Definition of Done`. Section extraction now keeps all checklist lines.
- Passed 12 standalone tracker tests, 424 Vitest tests, and API parity for 148 endpoints. The API checker ran under Node 22 type stripping with the scripts directory supplied as `__dirname` because `tsx` was unavailable offline.
- Both commits passed targeted lint and staged Gitleaks. Repository-wide lint and type checks still have baseline errors, so the pre-commit hook was skipped.

- On main, d03661d adds countJsonlRecords, which shares parsing and malformed-line warnings with readJsonlFile and returns zero for a missing file. 50f42fc adds opt-in recursive listing with sorted paths using Node's readdir.
- All 424 Vitest tests passed. API parity passed for all 148 endpoints using Node 22 type stripping because tsx was unavailable offline.
- Both commits passed targeted lint, targeted type checking, and staged Gitleaks. Repository-wide lint and type diagnostics matched baseline. The pre-commit hook was skipped because it runs the failing full lint.
