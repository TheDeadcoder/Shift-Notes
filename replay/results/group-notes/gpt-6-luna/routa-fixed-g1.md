# Team notes

- `toFolderSlug` normalizes Windows drive colons as hyphens; regression is covered in `src/core/storage/__tests__/folder-slug.test.ts`.
- File change aggregation now treats any non-delete update after a deletion as `modified`; the standalone tracker test uses `tsx`, which was unavailable offline in this container.
- File change output parsing now accepts both `+N -N` and `added N, removed N` formats.
- Task parsing uses `Acceptance Criteria` for `definitionOfDone` when no Definition of Done heading is present; section extraction currently captures only the first line.
- `countJsonlRecords(filePath)` counts parseable non-empty JSONL lines and returns 0 when the file is missing; tested in `src/core/storage/__tests__/jsonl-writer.test.ts`.
- `listJsonlFiles(dir, { recursive: true })` includes nested `.jsonl` files; default remains top-level only. Focused JSONL writer suite passes (13 tests).
- Checklist parsing accepts numbered Markdown markers such as `1. [x]`; `getChecklistProgress` rounds completed/non-cancelled items to a whole percent and returns 0 for empty/fully-cancelled lists.
- Checklist parser coverage lives in `src/client/utils/__tests__/checklist-parser.test.ts`; both checklist changes are committed separately.
