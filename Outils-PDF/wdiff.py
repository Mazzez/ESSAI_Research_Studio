#!/usr/bin/env python3
"""Compare le texte d'un PDF avec un .md (mots), affiche les différences."""
import re, sys, subprocess, difflib, unicodedata

def norm_words(t):
    t = unicodedata.normalize('NFC', t)
    t = t.replace(' ',' ').replace(' ',' ').replace(' ',' ')
    t = t.replace('’',"'").replace('‘',"'").replace('–','-').replace('—','-')
    t = re.sub(r'[*_`#>|]', ' ', t)
    t = re.sub(r'\[ \]', ' ', t)
    t = re.sub(r'https?://\S+', ' URL ', t)
    w = re.findall(r"[\wÀ-ÿœŒ'ᵉ°%$€.,:;!?()«»+/=≈→-]+", t)
    out=[]
    for x in w:
        x = x.strip('.,;:!?()«»')
        if x and x not in ('-',):
            out.append(x.lower())
    return out

def pdf_text(p, drop=()):
    t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
    lines=[]
    for l in t.split('\n'):
        s=l.strip()
        if re.fullmatch(r'\d+\s*/\s*\d+', s): continue
        if any(d in s for d in drop): continue
        lines.append(l)
    t='\n'.join(lines)
    t=re.sub(r'(\w)-\n(\w)', r'\1\2', t)   # césure
    return t

def md_text(p):
    t=open(p,encoding='utf-8').read()
    t=re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S)   # front matter
    t=re.sub(r'^\s*\|?\s*-{3,}.*$', '', t, flags=re.M)  # lignes |---|
    t=re.sub(r'\[(\d+)\]', r' [\1] ', t)
    return t

if __name__=='__main__':
    pdf, md = sys.argv[1], sys.argv[2]
    drop = sys.argv[3:]
    a = norm_words(pdf_text(pdf, drop))
    b = norm_words(md_text(md))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print(f'PDF {len(a)} mots, MD {len(b)} mots, ratio {sm.ratio():.4f}')
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': continue
        ctx=' '.join(a[max(0,i1-6):i1])
        print(f'--- {op} | …{ctx}')
        print('   PDF:', ' '.join(a[i1:i2])[:400])
        print('   MD :', ' '.join(b[j1:j2])[:400])
