set -e
. /tmp/case/common.sh
# The project's list of tools leaves out eslint, which its own check needs. The project's real repair was to add it.
[ "$STATE" = fixed ] && sed -i 's|^    "eslint-plugin-import":|    "eslint": "^9.0.0",\n    "eslint-plugin-import":|' package.json
# Added by us, same step and same tool as the Tax Court project uses:
printf 'npx lint-staged\n\n# Secrets scan on staged changes\ngitleaks protect --staged --redact --no-banner\n' > .husky/pre-commit
HUSKY=0 pnpm install --no-frozen-lockfile >/tmp/i.log 2>&1 || { tail -30 /tmp/i.log; exit 1; }
for p in core js mongo; do (cd packages/$p && npm run build >/tmp/b.log 2>&1) || { tail -20 /tmp/b.log; exit 1; }; done
start_history
git config core.hooksPath .husky/_ ; HUSKY= npx husky
