# Team notes

- 1b310b6 removes the Windows drive colon from TypeScript folder slugs. The Rust implementation still retains it.
- 5c5a09b marks deleted files as modified when rewritten. The tracker tests now run in regular Vitest under src/client/__tests__/.
- All 436 tests and the API parity checker passed. The full type check still reports baseline errors, and lint reports 160 existing warnings. The offline container lacks tsx, so the API checker ran via Node's TypeScript stripping.

- `5c5c129` adds written line counts and covers both formats in `src/client/__tests__/file-changes-tracker.test.ts`. The legacy tracker tests under `src/client/utils/__tests__/` are still excluded in this checkout.
- `4b6854b` uses Acceptance Criteria when the Definition of Done heading is absent. Task section extraction now keeps all lines up to the next H2.
- All 426 Vitest tests passed. API parity passed using Node TypeScript stripping with `__dirname` set to `scripts/` because `tsx` is unavailable offline. Type errors and 160 lint warnings match the baseline.

- `6ee2582` adds `countJsonlRecords`. It uses the existing reader, which loads the file and warns when skipping malformed lines. Missing files count as zero.
- `4d5dca7` adds opt-in recursive JSONL listing. The default lists only top-level files, and both modes return sorted paths.
- All 424 Vitest tests passed. API parity passed using Node's TypeScript stripping because `tsx` is unavailable offline. Type-check errors and 160 lint warnings match the baseline.

- `947b74f` supports ordered checklist markers (`1.` and `1)`). The new checklist tests run in regular Vitest from `src/client/__tests__/`.
- `d3afa0c` exports `getChecklistProgress`. It rounds to the nearest whole percent, excludes cancelled items, and returns 0 for empty or all-cancelled checklists.
- All 427 tests and API parity passed. The API checker ran with Node's TypeScript stripping because `tsx` is unavailable offline. Type-check errors match the baseline, and lint reports 158 warnings after removing two redundant regex escapes.
