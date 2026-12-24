import json,re,sys,os
sys.path.insert(0,'/home/claude/b2/arac'); from neden_bak import metinler,anlam,J,B
top=0; kel=lambda s:re.sub(r"[.,!?;:“”\"…]",' ',s.lower().replace('’',"'")).split()
for n in map(int,sys.argv[1:]):
    H=[]; f=B+f'icerik/f{n:02d}.json'
    if not os.path.exists(f): print(n,'dosya yok'); top+=1; continue
    try: e=json.load(open(f,encoding='utf8'))
    except Exception as x: print(n,'JSON bozuk',x); top+=1; continue
    if set(e)-{'alt','trm'}!={'n','gloss','kur','bosluk','cikan','don'} or e['n']!=n: H.append('alanlar: n gloss kur bosluk cikan don (alt, trm isteğe bağlı)'); print(n,H); top+=1; continue
    c,g,b,m=J('c',n),J('g',n),J('b',n),J('m',n); T=metinler(n); say=0
    for k in e['gloss']:
        if k not in [t[0] for t in T]: H.append('bilinmeyen metin '+k)
    for k,L,ek in T:
        P=[x[1] for x in L]; W={w.lower() for p in P for w in re.findall(r"[A-Za-z][A-Za-z'’-]*",p)}; G=e['gloss'].get(k,{}); G2={q.lower() for q in G}
        for w,v in G.items():
            say+=1
            if w.lower() not in W: H.append(f'gloss {k}: “{w}” metinde yok')
            if not v or len(v)>60: H.append(f'gloss {k} {w}: boş ya da uzun')
        for w in W:
            if w not in G2 and anlam(w,ek) is None and not any(re.search(r'\b'+re.escape(w[0].upper()+w[1:])+r'\b',p) for p in P): H.append(f'gloss {k}: “{w}” sözlükte yok, karşılık ver')
    def ned(ad,s):
        if not isinstance(s,str) or not 25<=len(s)<=190: H.append(f'{ad}: 25 ile 190 harf arası olmalı ({len(s) if isinstance(s,str) else s})'); return
        if re.search(r'[—–]| - ',s): H.append(f'{ad}: çizgi kullanma')
        if not re.search(r'[çğışöüÇĞİŞÖÜ]',s): H.append(f'{ad}: Türkçe görünmüyor')
        if s.count('“')!=s.count('”') or '"' in s: H.append(f'{ad}: tırnak “…” olmalı')
        if re.search(r'doğru cevap (bu|budur)',s,re.I): H.append(f'{ad}: gerekçe değil')
    K={f'{z}.{j}' for z in(0,1) for j,a in enumerate(g['ders'][z]) if a[0]=='kur'}
    if set(e['kur'])!=K: H.append('kur anahtarları: '+' '.join(sorted(K)))
    for k,s in e['kur'].items(): ned('kur '+k,s)
    if [len(x) for x in e['bosluk']]!=[len(q['b']) for q in g['bosluk']]: H.append('bosluk sayısı')
    for z,L in enumerate(e['bosluk']):
        for i,s in enumerate(L): ned(f'bosluk {z}.{i}',s)
    if len(e['cikan'])!=(len(b['uzun']['cikan']) if b.get('uzun') else 0): H.append('cikan sayısı')
    for i,s in enumerate(e['cikan']): ned(f'cikan {i}',s)
    D={f'{k}.{j}' for k in(0,1) for j in range(len(c['dugum'][k]['don']+g['don'][k]))}
    if set(e['don'])!=D: H.append('don anahtarları eksik ya da fazla')
    for k,s in e['don'].items(): ned('don '+k,s)
    Tm=[s for k,s in list(e['kur'].items())+list(e['don'].items())]+[s for L in e['bosluk'] for s in L]+e['cikan']
    if len(set(Tm))<len(Tm): H.append('aynı gerekçe birden çok yerde: '+str([s for s in set(Tm) if Tm.count(s)>1][:3]))
    for k,L in e.get('alt',{}).items():
        if k[0]=='g':
            if k[1:] not in K: H.append('alt anahtarı '+k); continue
            z,j=map(int,k[1:].split('.')); a=g['ders'][z][j]; h,ek,var=a[2],a[3],(a[4] if len(a)>4 else [])
        else:
            z,j=map(int,k.split('.')); x=(c['dugum'][z]['madde']+g['madde'][z])[j]; h=x[0].replace('[','').replace(']',''); ek=' '.join(x[2]).split(); var=x[4] if len(x)>4 else []
        H0=kel(h)+[w for q in ek for w in kel(q)]
        for a in L:
            if a==h or a in var: H.append(f'alt {k} zaten var: {a}')
            for w in set(kel(a)):
                if kel(a).count(w)>H0.count(w): H.append(f'alt {k}: “{w}” parçalarda yok: {a}'); break
    SAT={str(j) for j,q in enumerate(m['s']) if q[0] not in('fon','ses','?')}|{f'{j}.{i}' for j,q in enumerate(m['s']) if q[0]=='?' for i in range(len(q[2]))}
    for k,s in e.get('trm',{}).items():
        if n>21: H.append('trm yalnız 1-21'); break
        if k not in SAT or not s: H.append('trm satırı '+k)
    print(f"{n}: gloss {say}, alt {len(e.get('alt',{}))}, trm {len(e.get('trm',{}))}, HATA {len(H)}"); [print('  ',h) for h in H[:25]]; top+=len(H)
print('TOPLAM HATA',top)
