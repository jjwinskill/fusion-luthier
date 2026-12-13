#!/bin/sh
# Blocks a commit if staged content would leak private material. The patterns
# live in private/privacy-patterns.txt (never tracked, so the check itself
# reveals nothing). Usage: run before every commit; non-zero exit means stop.
cd "$(git rev-parse --show-toplevel)" || exit 2
fail=0
leaks=$(git diff --cached --name-only --diff-filter=ACMR | grep -E '^library/|^private/|research/downloads/|projects/_scratch/|\.(webp|pdf)$')
[ -n "$leaks" ] && { echo "Private paths staged:"; echo "$leaks"; fail=1; }
pat=private/privacy-patterns.txt
if [ -f "$pat" ]; then
  hits=$(git diff --cached --name-only --diff-filter=ACMR | grep -v '\.tsm$' | while read -r f; do
    [ -f "$f" ] && grep -lIiEf "$pat" "$f"; done)
  [ -n "$hits" ] && { echo "Private terms found in:"; echo "$hits"; fail=1; }
else
  echo "Missing $pat: the term check can't run"; fail=1
fi
[ $fail -eq 0 ] && echo "privacy check passed"
exit $fail
