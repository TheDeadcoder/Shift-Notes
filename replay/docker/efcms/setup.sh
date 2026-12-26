set -e
. /tmp/case/common.sh
# The real check file ends with a line that returns "failed" whenever circleci is not installed.
if [ "$STATE" = fixed ]; then
  sed -i 's/^\[ "\$HAS_CIRCLECI" -eq 1 \] && circleci config validate$/if [ "$HAS_CIRCLECI" -eq 1 ]; then circleci config validate; fi/' .husky/pre-commit
  grep -q 'fi$' .husky/pre-commit
fi
npm ci --ignore-scripts --no-audit --no-fund >/tmp/i.log 2>&1 || { tail -30 /tmp/i.log; exit 1; }
start_history
HUSKY= npx husky
