set -e
. /tmp/case/common.sh
if [ "$STATE" = fixed ]; then patch -p1 < /tmp/case/fix1.patch; patch -p1 < /tmp/case/fix2.patch; fi
printf '\n# Secrets scan on staged changes\ngitleaks protect --staged --redact --no-banner\n' >> .husky/pre-commit
npm ci --ignore-scripts --no-audit --no-fund >/tmp/i.log 2>&1 || { tail -30 /tmp/i.log; exit 1; }
start_history
HUSKY= npx husky
