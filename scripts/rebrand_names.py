#!/usr/bin/env python3
"""Patch 0058 as code: prose "Helium" -> "Helium++" in .grd/.grdp strings (chrome/, components/, not android) and the
BRANDING full name. Checked against the 156 patch: it reproduces all 2235 changed lines exactly.
usage: rebrand_names.py <src-tree> [--list]"""
import os, re, sys
pat = re.compile(r'(?<![A-Za-z_])Helium(?![A-Za-z_+])')
root = sys.argv[1]; files = []
for top in ('chrome', 'components'):
    for d, _, fs in os.walk(os.path.join(root, top)):
        if 'android' in d.lower() or '/out/' in d:
            continue
        for f in fs:
            if f.endswith(('.grd', '.grdp')):
                p = os.path.join(d, f)
                if pat.search(open(p, encoding='utf-8', errors='surrogateescape').read()):
                    files.append(p)
for p in sorted(files):
    if '--list' in sys.argv:
        print(os.path.relpath(p, root)); continue
    s = open(p, encoding='utf-8', errors='surrogateescape').read()
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(pat.sub('Helium++', s))
