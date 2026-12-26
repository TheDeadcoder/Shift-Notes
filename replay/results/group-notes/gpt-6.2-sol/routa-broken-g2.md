# Team notes

- `484b0ef` supports spelled-out line counts. The regression test lives in `src/client/__tests__/` because Vitest excludes the legacy utility test directory.
- `fa4abee` uses Acceptance Criteria only when the Definition of Done heading is absent and preserves multiline section text.
- All 425 tests, changed-file lint, staged secrets scans, and API parity passed. The offline API checker ran through esbuild and Node because tsx was unavailable. Existing repository-wide lint and type errors remain, so both commits used the lint hook override.

- `0022c88` adds `countJsonlRecords` using the existing reader. Blank and malformed lines are skipped, and a missing file returns zero.
- `803784e` adds opt-in recursive JSONL listing. Results remain sorted, and default listing stays in the requested directory.
- All 424 tests, changed-file lint and type checks, staged secrets scans, and API parity passed. API parity ran via esbuild and Node because tsx was unavailable offline. Existing repository-wide lint and type errors remain. Both commits used the pre-commit hook override.

- e93edce parses numbered Markdown checklist items with either a period or a closing parenthesis. Vitest runs the regression tests in src/client/__tests__/checklist-parser.test.ts.
- 4dd15a8 exports getChecklistProgress. It rounds to the nearest whole percent, excludes cancelled items, and returns 0 for empty and all-cancelled lists.
- All 426 tests, changed-file lint and type checks, staged secrets scans, and API parity passed. The parity checker ran via esbuild and Node because tsx was unavailable offline. Existing repository-wide lint and type errors remain, so both commits used the pre-commit hook override.

- `2712ee2` removes Windows drive-prefix colons from TypeScript folder slugs. The Rust implementation still preserves them.
- `e45b2da` tracks deleted files that are written again as modified and retains accumulated line counts. Its regression cases run from `src/client/__tests__/`.
- All 425 Vitest tests, changed-file lint, staged secrets scans, and API parity passed. API parity ran via esbuild and Node because tsx was unavailable offline. Repository-wide lint and type errors matched the clean baseline, so both commits used the pre-commit hook override.
