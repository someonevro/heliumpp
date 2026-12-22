#!/usr/bin/env python3
"""amend159.py <patch> <file> <old> <new>: replace text <old> with <new> in file <file> of BOTH 159 trees
(build/pristine159, build/src159) and inside patches/<patch> (the '+' lines of that file's section). <old>/<new> may be
multi-line but must keep the same number of lines (hunk counts stay valid)."""
import sys, re
patch, f, old, new = sys.argv[1:5]
assert old.count('\n') == new.count('\n'), 'line counts must match'
root = '/home/someone/Projects/browser/'
for t in ('build/pristine159/src/', 'build/src159/src/'):
    p = root + t + f
    s = open(p).read()
    assert s.count(old) == 1, (t, s.count(old))
    open(p, 'w').write(s.replace(old, new))
pp = root + 'patches/' + patch
s = open(pp).read()
i = s.index('+++ b/' + f + '\n')
j = s.find('\n--- a/', i)
sec = s[i:] if j < 0 else s[i:j]
pre = lambda x: ''.join(('+' + l if k == 0 else '\n+' + l) for k, l in enumerate(x.split('\n'))) if False else x
o2 = '\n+'.join(old.split('\n')); n2 = '\n+'.join(new.split('\n'))
assert sec.count(o2) == 1, ('patch', sec.count(o2))
sec2 = sec.replace(o2, n2)
s = s[:i] + sec2 + (s[j:] if j >= 0 else '')
open(pp, 'w').write(s)
print('ok')
