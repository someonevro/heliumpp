# Inserts the Helium++ step (apply_ours.py) into helium-windows' build.py.
# Usage: python hook_build_py.py <helium-windows>/build.py   (helium-windows 0.23.4.1, a2c0cdd)
import sys
from pathlib import Path

path = Path(sys.argv[1])
text = path.read_text(encoding='utf-8')
anchor = '    remoteexec.configure()\n'
hook = ("    # Helium++: our patches and files, after Helium's (see heliumpp/windows/apply_ours.py)\n"
        "    sys.path.insert(0, str(ROOT_DIR / 'heliumpp' / 'windows'))\n"
        "    import apply_ours\n"
        "    apply_ours.apply(SOURCE_TREE, source._PATCH_BIN)\n")
if hook in text:
    sys.exit(0)
if text.count(anchor) != 1:
    sys.exit(f'{path}: anchor found {text.count(anchor)} times, expected 1 (helium-windows changed?)')
text = text.replace("import argparse\nimport time\n", "import argparse\nimport sys\nimport time\n", 1)
text = text.replace("from scripts import DOWNLOAD_CACHE, OUT_DIR, SOURCE_TREE, gn, remoteexec, source",
                    "from scripts import DOWNLOAD_CACHE, OUT_DIR, ROOT_DIR, SOURCE_TREE, gn, remoteexec, source", 1)
if 'import sys\n' not in text or 'ROOT_DIR, SOURCE_TREE' not in text:
    sys.exit(f'{path}: imports not found (helium-windows changed?)')
# apply_ours creates out/Default (fonts), so build.py's "--ci and out/Default exists" test skipped writing
# args.gn and gn gen used Chromium's defaults (debug, chromium-style plugin, service discovery on).
args_test = "    if not args.ci or not OUT_DIR.exists():\n"
if text.count(args_test) != 1:
    sys.exit(f'{path}: args.gn test found {text.count(args_test)} times, expected 1 (helium-windows changed?)')
text = text.replace(args_test, "    if not args.ci or not (OUT_DIR / 'args.gn').exists():\n")
# Stop before compiling when args.gn lacks the release settings: a skipped args.gn once gave 14 h debug builds.
enter = '    timeout = None\n'
if text.count(enter) != 1:
    sys.exit(f'{path}: build-dir anchor found {text.count(enter)} times, expected 1 (helium-windows changed?)')
text = text.replace(enter, "    if 'is_official_build=true' not in (OUT_DIR / 'args.gn').read_text(encoding='utf-8'):\n"
                           "        sys.exit('Helium++: out/Default/args.gn lacks is_official_build=true')\n" + enter)
path.write_text(text.replace(anchor, anchor + hook), encoding='utf-8')
# Keep compiling after a failed step, so one CI stage reports every compile error instead of the first.
gn_py = path.parent / 'scripts' / 'gn.py'
gn_text = gn_py.read_text(encoding='utf-8')
keep = "    command += ['-C', 'out\\\\Default', *targets]\n"
if "'-k', '0'" not in gn_text:
    if gn_text.count(keep) != 1:
        sys.exit(f'{gn_py}: autoninja line found {gn_text.count(keep)} times, expected 1 (helium-windows changed?)')
    gn_py.write_text(gn_text.replace(keep, "    command += ['-k', '0', '-C', 'out\\\\Default', *targets]\n"), encoding='utf-8')
