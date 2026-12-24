import json,re,sys,os
sys.path.insert(0,'/home/claude/b2/arac'); from cila_bak import metinler,anlam
B='/home/claude/b2/icerik/'; top=0
kel=lambda s:sorted(re.sub(r"[.,!?;:“”\"…]",' ',s.lower().replace('’',"'")).split())
for n in map(int,sys.argv[1:]):
    H=[]; f=B+f'e{n:02d}.json'
    if not os.path.exists(f): print(n,'dosya yok'); top+=1; continue
    try: e=json.load(open(f,encoding='utf8'))
    except Exception as x: print(n,'JSON bozuk',x); top+=1; continue
    c,b,T=metinler(n); g=json.load(open(B+f'g{n:02d}.json',encoding='utf8'))
    if set(e)!={'n','gloss','rolalt','rolyan','donalt'} or e['n']!=n: H.append('alanlar: n gloss rolalt rolyan donalt olmalı')
    say=0
    for k,L,ek in T:
        W={w.lower() for p in L for w in re.findall(r"[A-Za-z][A-Za-z'’-]*",p)}; G=e['gloss'].get(k,{})
        for w,v in G.items():
            say+=1
            if w.lower() not in W: H.append(f'gloss {k}: “{w}” metinde yok')
            if not v or len(v)>60: H.append(f'gloss {k} {w}: boş ya da uzun')
        for w in W:
            if w not in {q.lower() for q in G} and anlam(w,ek) is None and not any(re.search(r'\b'+re.escape(w[0].upper()+w[1:])+r'\b',p) for p in L): H.append(f'gloss {k}: “{w}” sözlükte yok, karşılık ver')
    for k in e['gloss']:
        if k not in [t[0] for t in T]: H.append('bilinmeyen metin '+k)
    if len(e['rolalt'])!=len(b['rol']['s']): H.append('rolalt sayısı')
    else:
        for x,A in zip(b['rol']['s'],e['rolalt']):
            for a in A:
                if kel(a)!=kel(x[3]): H.append('rolalt kelimeleri farklı: '+a)
                if a==x[3]: H.append('rolalt aynı: '+a)
    R={str(r[0]):r[1] for r in c['konusma']['rol']}
    for j,L in e['rolyan'].items():
        if j not in R: H.append('rolyan satırı oyuncunun değil: '+j)
        if len(L)!=2 or L[0]==L[1] or c['konusma']['s'][int(j)][1] in L: H.append('rolyan '+j+': iki farklı yanlış olmalı')
    for i,A in e['donalt'].items():
        k,j=map(int,i.split('.')); x=(c['dugum'][k]['don']+g['don'][k])[j]
        for a in A:
            if n<=30 and [w for w in kel(a) if w!='then']!=kel(x[1]): H.append(f'donalt {i} kelimeleri farklı: '+a)
            if a==x[1]: H.append(f'donalt {i} aynı')
            if re.search(r", (however|nevertheless|therefore|moreover|on the other hand|as a result|consequently)\b",a) and not re.search(r'[.;] ',a): H.append(f'donalt {i}: bağlaçtan önce nokta ya da noktalı virgül')
    print(f'{n}: gloss {say}, HATA {len(H)}'); [print('  ',h) for h in H[:25]]; top+=len(H)
print('TOPLAM HATA',top)
