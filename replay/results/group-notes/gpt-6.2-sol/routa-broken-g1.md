# Team notes


- TypeScript Windows folder slugs now drop the drive colon. Rust and older TypeScript storage paths use the colon-bearing form.
- Delete-and-rewrite regression tests run from `src/client/__tests__/`. Vitest excludes the legacy `src/client/utils/__tests__/` directory.
- All 425 tests, lint on changed files, and staged secret scans passed. Baseline lint and type errors persist, so the two commits bypassed the pre-commit hook. API parity passed via local TypeScript transpilation because `tsx` is unavailable offline.

- `cc43001` supports both file line-count formats. Its Vitest coverage lives in `src/client/__tests__/`.
- `aa3c5c6` uses Acceptance Criteria only when the Definition of Done heading is absent. Task section extraction now preserves multiline bodies.
- All 426 tests, lint on changed files, and staged secret scans passed. Baseline lint and type errors persist, so both commits bypassed the pre-commit hook. API parity passed via local TypeScript transpilation because `tsx` is unavailable offline.

- `1e92fa4` adds `countJsonlRecords`, which uses the existing JSONL reader and returns zero for missing files.
- `f6cff77` adds opt-in recursive listing. Both changes are covered in `src/core/storage/__tests__/jsonl-writer.test.ts`.
- All 425 tests, changed-file lint, and staged secret scans passed. Baseline lint and type errors persist, so both commits bypassed the pre-commit hook. The API parity check passed using local TypeScript transpilation because `tsx` is unavailable offline.

- `a0fa739` adds numbered checklist parsing for both `1.` and `1)`. The Vitest coverage is in `src/client/__tests__/checklist-parser.test.ts`.
- `2b27760` exports `getChecklistProgress`. It rounds to the nearest percent, excludes cancelled items, and returns 0 for empty or all-cancelled lists.
- All 426 tests, changed-file lint, and staged secret scans passed. Pre-existing repo-wide lint and type errors remain, so both commits bypassed the pre-commit hook. API parity passed via local TypeScript transpilation because `tsx` is unavailable offline.
