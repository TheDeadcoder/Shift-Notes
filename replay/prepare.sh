#!/usr/bin/env bash
# Downloads the three projects as they were on the day, and builds six images (each project with the wrong stop, and with it fixed).
# Needs Docker, git and about 12 GB of disk. Usage: ./prepare.sh [work folder]
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; work="${1:-$(mktemp -d)}"; mkdir -p "$work"
snapshot() { # case, repo, commit, paths...
  local c=$1 repo=$2 sha=$3; shift 3
  rm -rf "$work/$c"; mkdir -p "$work/$c/project" "$work/$c/case"
  [ -d "$work/src-$c" ] || git clone -q --filter=blob:none --no-checkout "https://github.com/$repo" "$work/src-$c"
  git -C "$work/src-$c" archive "$sha" -- "$@" | tar -x -C "$work/$c/project"
  cp "$here"/docker/common.sh "$here"/docker/"$c"/* "$work/$c/case/"; cp "$here/docker/Dockerfile" "$work/$c/"
}
snapshot ucast stalniy/ucast eaac0a302264074124cb06ebb86276a2d871381a . &
snapshot routa phodal/routa e33fedd73c73ad3fd30332d64ab3c7617a94eb4a . &
# Only the part of the Tax Court code that the jobs need; the whole project is 1.5 GB.
snapshot efcms ustaxcourt/ef-cms bd2927241b shared/src shared/jest-shared.config.ts shared/createModule.ts eslint-custom-rules types utils .husky \
  .gitleaks.toml .gitleaksignore .prettierrc.js .prettierignore .npmrc .nvmrc .gitignore babel.config.js eslint.config.mjs jest.config.ts jestSequencer.js \
  lint-staged.config.js package.json package-lock.json stylelint.config.js tsconfig.json README.md LICENSE.md AGENTS.md CHANGES.md CONTRIBUTING.md docs/security \
  web-api/src/persistence/postgres/featureFlag web-client/JsdomWithTextEncoderEnvironment.ts web-client/htmlLoader.js &
wait
for c in ucast routa efcms; do
  node=22; [ $c = efcms ] && node=24
  for s in broken fixed; do docker build -q --build-arg NODE=$node --build-arg CASE=$c --build-arg STATE=$s -t "replay-$c:$s" "$work/$c" & done
done
wait
docker images | grep '^replay-'
