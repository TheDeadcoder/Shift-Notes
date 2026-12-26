# Team notes

- Checklist commits on main are a7ca084 (numbered markers) and 88749e9 (rounded progress excluding cancelled items).
- Run the new checklist tests with `npm run test -- --run src/client/__tests__/checklist-parser.test.ts`. The standard suite excludes the legacy utility test directory.
- The full suite passed (424 tests). Lint reported baseline warnings, and the full type check reported the same baseline errors. The API parity script passed via local TypeScript because `tsx` is unavailable offline.

- On main, 6c1315e fixes TypeScript Windows folder slugs. The Rust slug helper still retains the drive colon.
- On main, e84bdac makes rewritten deleted files show as modified. Its regression test is in `src/client/__tests__/file-changes-tracker.test.ts` and runs with the standard suite.
- All 424 tests and the changed-file type check passed. Full lint and type-check findings matched baseline. API parity passed using local TypeScript because `tsx` is unavailable offline.

- On main, 5436183 adds support for `added 123, removed 45`. The tracker regression test runs in the standard Vitest suite.
- On main, 57ddd45 uses `## Acceptance Criteria` when the task has no `## Definition of Done` heading.
- All 425 tests and the changed-file type check passed. Full lint warnings and type errors matched baseline. API parity passed via local TypeScript because `tsx` is unavailable offline.

- On main, 11206f3 exports `countJsonlRecords`, which uses the existing reader and returns zero for missing files.
- On main, e343062 adds `listJsonlFiles(dir, { recursive: true })`. The default still lists only top-level files, and both modes return sorted paths.
- All 424 tests and the changed-file type check passed. Full lint warnings and type errors matched baseline. API parity passed via local TypeScript because `tsx` is unavailable offline.
