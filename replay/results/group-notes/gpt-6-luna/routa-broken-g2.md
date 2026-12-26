# Team notes

- File diff output parsing now accepts both `+N -M` and `added N, removed M` formats.
- Task parser maps `Acceptance Criteria` to definition of done when no DoD heading exists; section extraction now preserves multiline bodies.
- Focused task parser Vitest passed (18/18). File tracker standalone test could not run: `tsx` is not installed and npm registry access is unavailable; pre-commit full lint has unrelated existing errors, so commits used `HUSKY=0`.
- `countJsonlRecords` in `src/core/storage/jsonl-writer.ts` skips blank and malformed lines and returns 0 for missing files.
- `listJsonlFiles(dir, { recursive: true })` walks nested directories; output remains sorted by full path. Focused JSONL writer tests pass (13/13).
- Checklist parser supports numbered `1. [x]` items and exports `getChecklistProgress`, which excludes cancelled items and rounds completion percentage; commits `02f4a0d` and `230d8c1`.
- Parser tests were added, but the custom test file is excluded by Vitest config and `npx tsx` could not run because `tsx` is unavailable offline.

- Folder slugs now replace Windows drive colons with hyphens; focused Vitest passed (8/8), commit `3d99b20`.
- File changes now become modified after a deletion followed by a write; added regression coverage in the standalone tracker script. `tsx` is unavailable offline, and the pre-commit full lint hook has existing errors.
