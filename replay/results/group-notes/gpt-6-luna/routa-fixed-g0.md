# Team notes

- Checklist parser accepts numbered markdown checklist markers and exports `getChecklistProgress` (cancelled items are excluded; empty eligible sets return 0).
- Focused checklist tests are in `src/client/utils/__tests__/checklist-parser.test.ts`; run with local TypeScript compiler if `tsx` is unavailable.
- Windows drive-letter colons are removed before path separators are slugged, so `C:\\Users\\...` becomes `C-Users-...`.
- File changes tracker tests use a small custom runner and are excluded by Vitest; `npx tsx src/client/utils/__tests__/file-changes-tracker.test.ts` can stall in the offline container.
- Task block section extraction now preserves multi-line section bodies; parser tests cover Acceptance Criteria as the definition-of-done fallback.
- `countJsonlRecords` counts parseable nonblank JSONL lines and returns 0 for missing files; `listJsonlFiles(dir, { recursive: true })` includes nested folders while the default remains flat.
