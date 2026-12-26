# Team notes

- `62c4f77` adds worded edit counts. The regression test lives in `src/client/__tests__` because Vitest excludes the legacy utility tests.
- `a512a96` uses Acceptance Criteria when Definition of Done is absent. The core parser now preserves multiline section bodies.
- All 425 unit tests passed. Lint passed with 160 warnings. TypeScript reproduced the 17 baseline errors in ACP and workflow tests.
- The offline container lacks `tsx`. API parity passed after transpiling the existing checker with the installed TypeScript compiler.

- `71e09a7` adds `countJsonlRecords` using the existing JSONL parser, which skips blank and malformed lines and returns zero for a missing file.
- `89e35ad` adds sorted subfolder results with `listJsonlFiles(dir, { recursive: true })`. Both changes have coverage in the storage JSONL Vitest suite.
- This checkout passed 424 unit tests, lint with 160 warnings, and the offline API parity check via TypeScript transpilation. TypeScript reported the same 17 baseline errors.

- `21633ea` supports numbered checklist markers (`1.` and `1)`). Coverage lives in `src/client/__tests__/checklist-parser.test.ts`.
- `1b8a8ef` exports `getChecklistProgress`, rounded to the nearest whole percent. Cancelled items are excluded, and empty or all-cancelled lists return 0.
- All 428 tests passed. Lint reported 160 warnings, and TypeScript reproduced the same 17 baseline errors. API parity passed using the installed TypeScript compiler because the offline container lacks `tsx`.

- `58fe6f7` removes the Windows drive-letter colon from TypeScript folder slugs and adds regression coverage. Rust still produces the old Windows slug, and legacy directories keep their original names.
- `3bdba56` records deleted files as modified when rewritten and preserves line totals. The regression lives in `src/client/__tests__` because Vitest excludes the legacy utility tests.
- All 425 unit tests passed. Lint reported 160 warnings, and TypeScript reproduced the 17 baseline errors. API parity passed using the installed TypeScript compiler.
