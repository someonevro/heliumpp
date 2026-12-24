# Makes helium-macos' devutils/shared.sh apply Helium++ (macos/apply_ours.py) at the end of
# prepare_sources. Usage: hook_shared_sh.py <helium-macos root>
import sys
from pathlib import Path

shared = Path(sys.argv[1]) / 'devutils' / 'shared.sh'
text = shared.read_text()
end = '\n  helium_resources\n}\n'
if text.count(end) != 1:
    sys.exit(f'{shared}: end of prepare_sources not found')
shared.write_text(text.replace(
    end, '\n  helium_resources\n  python3 "$_root_dir/heliumpp/macos/apply_ours.py" "$_root_dir" || return\n}\n'))

# Keep compiling after a failed step, so one CI hop reports every compile error instead of the first.
text = shared.read_text()
old = 'autoninja.py" -C "$_out_dir"'
if "autoninja.py\" -k 0" not in text:
    if text.count(old) != 1:
        sys.exit(f'{shared}: autoninja line found {text.count(old)} times, expected 1')
    shared.write_text(text.replace(old, 'autoninja.py" -k 0 -C "$_out_dir"'))
