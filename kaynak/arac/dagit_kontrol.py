# kullanim: python3 arac/dagit_kontrol.py A|B1|B2   -> dagitim/<LV>.txt dosyasini denetler
import sys,json,re
sys.path.insert(0,'/home/claude/b2/arac')
from mufredat import hepsi
D='/home/claude/b2/dagitim/'
lv=sys.argv[1]; pool=json.load(open(D+'havuz.json')); P=pool[lv]
other={w.lower() for k,v in pool.items() if k!=lv for w in v}
H=[x for x in hepsi() if (x['lv'] in('A1','A2') if lv=='A' else x['lv']==lv)]
want={x['n'] for x in H}; seen={}; ok=True; new=[]; multi=0
for l in open(D+lv+'.txt',encoding='utf8'):
    l=l.strip()
    if not l: continue
    m=re.match(r'(\d+)\s*:\s*(.+)$',l)
    if not m: print('BIÇİM?',l[:80]); ok=False; continue
    n=int(m[1]); ws=[w.strip() for w in m[2].split(',') if w.strip()]
    if n not in want: print('şehir no?',n); ok=False
    want.discard(n)
    if len(ws)!=40: print(f'şehir {n}: {len(ws)} kelime (40 olmalı)'); ok=False
    for w in ws:
        k=w.lower() if w not in('May','March') else w
        if k in seen: print(f'TEKRAR: {w} şehir {seen[k]} ve {n}'); ok=False
        seen[k]=n
        if ' ' in w: multi+=1
        elif w not in P:
            new.append(w)
            if w.lower() in other: print(f'BAŞKA SEVİYENİN HAVUZUNDA: {w} (şehir {n})'); ok=False
if want: print('eksik şehirler',sorted(want)); ok=False
left=[w for w in P if (w.lower() if w not in('May','March') else w) not in seen]
print('havuz dışı eklenen tek kelimeler:',len(new),new)
print('çok sözcüklü kalıplar:',multi)
print('havuzdan kullanılmayan:',len(left),' '.join(left))
print('SONUÇ:', 'TAMAM' if ok else 'DÜZELTME GEREK')
