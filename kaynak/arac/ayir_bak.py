import sys,json,os
B='/home/claude/b2/icerik/'; J=lambda f:json.load(open(B+f,encoding='utf8'))
if sys.argv[1]!='dene':
    for n in map(int,sys.argv[1:]):
        g,c=J(f'g{n:02d}.json'),J(f'c{n:02d}.json'); print(f'=== {n}. ŞEHİR')
        for z,A in enumerate(g['ayir']):
            print(f' OYUN {z} (konu: {c["dugum"][z]["ad"]}) yönerge: {A["yon"]} | sepetler: '+' / '.join(A['sepet'])); [print(f'   {i}. {k[0]}  →  {A["sepet"][k[1]]}') for i,k in enumerate(A['k'])]
else:
    top=0
    for n in map(int,sys.argv[2:]):
        H=[]; g=J(f'g{n:02d}.json')
        try: h=J(f'h{n:02d}.json')
        except Exception as e: print(n,e); top+=1; continue
        if set(h)!={'n','ayir'} or h['n']!=n or [len(x) for x in h['ayir']]!=[len(A['k']) for A in g['ayir']]: H.append('alan ya da sayı')
        else:
            for z,L in enumerate(h['ayir']):
                if len(set(L))<len(L): H.append(f'{z}: aynı satır')
                for i,s in enumerate(L):
                    if not 12<=len(s)<=80: H.append(f'{z}.{i} uzunluk {len(s)}')
                    if '—' in s or '–' in s or '"' in s: H.append(f'{z}.{i} çizgi ya da düz tırnak')
        print(n,'HATA',len(H),H[:8]); top+=len(H)
    print('TOPLAM HATA',top)
