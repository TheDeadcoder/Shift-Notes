# Team notes

- Tool output line counts now recognize both `+N -N` and `added N, removed N` formats.
- Task parsing uses Acceptance Criteria as definition of done when no Definition of Done heading exists; section extraction preserves multiline content.
- The file changes tracker test directory is excluded by Vitest config, so that test cannot be run with the standard command.
- `countJsonlRecords` counts parseable nonblank JSON lines; malformed lines are ignored like `readJsonlFile`.
- `listJsonlFiles(dir, { recursive: true })` includes nested directories; the one-argument call stays non-recursive.
- Checklist parsing accepts numbered markdown items (`1. [ ]`); progress excludes cancelled items and rounds the completed share to a whole percent.
- File changes tracker regression test passes when bundled with `node_modules/.bin/esbuild` and run with Node; `tsx` is not installed locally and `npx tsx` requires network access.
