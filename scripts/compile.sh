#!/usr/bin/env bash
# Compile Helium/Chromium inside the chromium-builder image. Only ninja/siso, none of Helium's
# non-idempotent prep steps. build/ is mounted at its host path because gn bakes in absolute paths. Usage: scripts/compile.sh [-j N] [extra autoninja args]
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
jobs=8   # 15 GB RAM: ThinLTO links are memory-heavy, stay below 12 threads
if [ "${1:-}" = "-j" ]; then jobs="$2"; shift 2; fi
# OUT=out/V3 builds the x86-64-v3 variant (its args.gn sets heliumpp_x86_64_v3=true).
out="${OUT:-out/Default}"   # SRC=src159/src compiles the Chromium 159 tree
# Single source of truth for the onboarding page; touch the dir vite watches only when it changed.
dest="$root/build/${SRC:-src}/components/helium_onboarding/src/lib/presets.json"
if ! cmp -s "$root/shared/presets.json" "$dest"; then
    cp "$root/shared/presets.json" "$dest"
    touch "$root/build/${SRC:-src}/components/helium_onboarding/src"
fi
# Same for the onboarding "new tab page" previews (made by scripts/make_ntp_previews.sh, binary, so not in a patch).
mkdir -p "$root/build/${SRC:-src}/components/helium_onboarding/src/assets/ntp-previews"
cp "$root"/shared/ntp-previews/*.webp "$root/build/${SRC:-src}/components/helium_onboarding/src/assets/ntp-previews/"
# Design tokens (shared/design/tokens.css) for every WebUI page, served as chrome://resources/css/heliumpp_tokens.css.
tokens="$root/build/${SRC:-src}/ui/webui/resources/css/heliumpp_tokens.css"
cmp -s "$root/shared/design/tokens.css" "$tokens" || cp "$root/shared/design/tokens.css" "$tokens"
# UI font Figtree (SIL OFL 1.1, shared/fonts/figtree; patch 0125) next to the binary where the browser looks for
# it. The dir is replaced so no older font (Satoshi, not redistributable) is left behind for packaging.
rm -rf "$root/build/${SRC:-src}/$out/fonts"; mkdir -p "$root/build/${SRC:-src}/$out/fonts"
cp "$root"/shared/fonts/figtree/* "$root/build/${SRC:-src}/$out/fonts/"
# vite never cleans its output dir; stale hashed files overflow the grd's fixed resource ID range
# (IdRangeOverflow). Wiping it forces a vite run on every compile (costs ~a minute) but is always correct.
rm -rf "$root/build/${SRC:-src}/$out/gen/components/helium_onboarding/dist"
# LIMITS="--cpus=3 --memory 6g" caps a long build while the computer is in use (default: none).
# shellcheck disable=SC2086
docker run --rm -i --memory ${MEM:-8g} --memory-swap 24g ${LIMITS:-} -u "$(id -u):$(id -g)" \
    -e HOME="$root/build/home" -e SISO_PATH="$root/build/${SRC:-src}/third_party/siso/cipd/siso" \
    -v "$root/build:$root/build" -w "$root/build/${SRC:-src}" chromium-builder:trixie-slim \
    sh -c '[ -f "$0/args.gn" ] || { echo "no $0/args.gn" >&2; exit 1; }; [ -f "$0/build.ninja" ] || buildtools/linux64/gn gen "$0" || exit 1; exec nice -n 19 python3 "$@"' "$out" \
    third_party/depot_tools/autoninja.py -C "$out" -j "$jobs" chrome chromedriver "$@"
