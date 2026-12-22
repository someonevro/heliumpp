#!/usr/bin/env bash
# One rebase step for the 159 tree: run prepare; if a patch fails, start its refresh and print the rejects.
#   scripts/step159.sh            apply as many patches as possible, then show the first failure's rejects
#   scripts/step159.sh finish     finish the patch being refreshed (after the .rej files are fixed and deleted), then step
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; t="$root/build/pristine159"
cd "$root"
if [ "${1:-}" = finish ]; then
  p="$(ls "$t/rebase-snap" | head -1)"; scripts/rebase_patch.sh "$t" "$p" finish || exit 1
fi
out="$("$root/scripts/prepare_source159.sh" "$t" 2>&1 | grep -v "Path has no subst\|^INFO\|^ *[0-9]* ")"
echo "$out" | tail -2; echo "applied: $(wc -l < "$t/src/.ours.applied") / $(grep -c . patches/series)"
p="$(echo "$out" | sed -n 's/^FAILED: //p')"; [ -n "$p" ] || { echo "ALL APPLIED"; exit 0; }
scripts/rebase_patch.sh "$t" "$p" start 2>&1 | grep -v "^patching\|succeeded\|^checking" | head -15
for r in $(find "$t/src" -name '*.rej' -newer patches/series); do echo "=== ${r#$t/src/}"; head -${REJ_LINES:-70} "$r"; done
