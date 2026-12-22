#!/usr/bin/env bash
# retarget159.sh <patch> <old-file> <new-file>: the patch's target file moved in 159. Points the patch header and the
# rebase snapshot at the new file (snapshot = its current, unedited content); then edit the file and run step159.sh finish.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; t="$root/build/pristine159"
p="$1"; old="$2"; new="$3"; s="$t/rebase-snap/$p"
mkdir -p "$s/$(dirname "$new")"; [ -e "$s/$new" ] || cp -p "$t/src/$new" "$s/$new"
find "$t/src" -name '*.rej' -newer "$root/patches/series" -delete
sed -i "s#$old#$new#g" "$root/patches/$p"
