#!/usr/bin/env python3
"""Compare deux PDF page par page (pixels, 100 dpi)."""
import sys, subprocess, tempfile, glob, os
from PIL import Image, ImageChops
a, b = sys.argv[1], sys.argv[2]
d = tempfile.mkdtemp()
subprocess.run(['pdftoppm','-r','100','-png',a,f'{d}/a'],check=True)
subprocess.run(['pdftoppm','-r','100','-png',b,f'{d}/b'],check=True)
fa = sorted(glob.glob(f'{d}/a-*.png')); fb = sorted(glob.glob(f'{d}/b-*.png'))
print(f'pages : {len(fa)} contre {len(fb)}')
tot=0
for x,y in zip(fa,fb):
    ia, ib = Image.open(x).convert('RGB'), Image.open(y).convert('RGB')
    if ia.size != ib.size:
        print(os.path.basename(x), 'tailles différentes', ia.size, ib.size); continue
    diff = ImageChops.difference(ia, ib).convert('L').point(lambda v: 255 if v>16 else 0)
    n = sum(1 for v in diff.getdata() if v)
    bb = diff.getbbox()
    tot+=n
    print(os.path.basename(x)[2:], 'pixels différents :', n, 'zone :', bb)
print('total :', tot)
