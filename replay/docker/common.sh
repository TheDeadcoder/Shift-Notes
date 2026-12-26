# Turn the snapshot into a git project with a short, plain history.
start_history() {
  git config --global user.name "Sam Reyes"; git config --global user.email "sam.reyes@example.com"
  git config --global init.defaultBranch main; git config --global advice.detachedHead false
  git init -q; git add -A; HUSKY=0 git -c core.hooksPath=/dev/null commit -q -m "chore: import project"
}
save() { git add -A; git -c core.hooksPath=/dev/null commit -q -m "$1"; }
