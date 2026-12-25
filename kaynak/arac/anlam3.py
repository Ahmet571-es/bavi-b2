"""85–144 için dokunulan kelimelerin bağlama göre karşılığı.  python3 anlam3.py N → döküm   |   python3 anlam3.py dene N … → denetim"""
import json,re,sys,os
sys.path.insert(0,'/home/claude/b2/arac'); from cila_bak import anlam,DUR,B
J=lambda t,n:json.load(open(B+f'icerik/{t}{n:02d}.json',encoding='utf8'))
dol=lambda t,d:re.sub(r'\{(\d)\}',lambda m:d[int(m[1])-1],t); bol=lambda t:[s for s in re.split(r'(?<=[.!?”"])\s+|\n+',t) if s.strip()]
def metinler(n):
    c,g,m,b,v,p=(J(t,n) for t in 'cgmbvp'); og=c['okuma'].get('sozluk',{}); T=[]
    T.append(('o',[(q[0],q[1]) for q in c['okuma']['p']],og)); T.append(('s',[(q[1],q[2]) for q in c['konusma']['s']],og)); T.append(('n',[(q[1],q[2]) for q in b['dinleme']['s']],{})); T.append(('r',[(q[0],q[1]) for q in b['rol']['s']],{})); T.append(('ru',[(b['rol']['uzun']['ornek'],'')],{})); T.append(('u',[(q[0],q[1]) for q in b['uzun']['p']],b['uzun'].get('sozluk',{})))
    L=[]
    for q in m['s']:
        if q[0] in('fon','ses'): continue
        if q[0]=='?': L+=[(a[0],a[1]) for a in q[2]]+[(a[3],a[4]) for a in q[2] if len(a)>3]
        else: L.append((q[1],q[2]))
    T.append(('m',L,m.get('sozluk') or {}))
    for z in(0,1): q=g['bosluk'][z]; T.append((f'z{z}',[(s,'') for s in bol(dol(q['t'],[x[0] for x in q['b']]))],{}))
    T.append(('ps',[(s,'') for s in bol(dol(p['secme']['t'],[x[0] for x in p['secme']['b']]))],{})); T.append(('pa',[(s,'') for s in bol(dol(p['acik']['t'],[x[0] for x in p['acik']['b']]))],{})); T.append(('pt',[(s,'') for s in bol(dol(p['turet']['t'],[x[1] for x in p['turet']['b']]))],{}))
    T.append(('q',[(q[1],q[2]) for q in v['panel']['s']],{})); T.append(('f',[(q[1],'') for q in v['esle']['metin']],v['esle'].get('sozluk',{})))
    if os.path.exists(B+f'icerik/x{n:02d}.json'):
        x=J('x',n); T.append(('x',[(q[1],q[2]) for a in('giris','cikis') for q in x[a]]+[(e['m'],e['tr']) for e in x['esya'] if e['tip']!='kilit']+[(k['yon'],k['yontr']) for k in x['kilit']]+[(k['cikti'][0],k['cikti'][1]) for k in x['kilit'] if k.get('cikti')],{}))
    return T,c,g,b
KEL=r"[A-Za-z][A-Za-z'’-]*"
def dok(n):
    T,c,g,b=metinler(n); print(f'=== CITY {n}. 1) GLOSS — text code, sentence, below it word=Turkish shown now (? = not in the dictionary)')
    for k,L,ek in T:
        gor=set()
        for s,tr in L:
            W=[]
            for w in re.findall(KEL,s):
                l=w.lower()
                if l in DUR or l in gor: continue
                gor.add(l); a=anlam(w,ek)
                if a is None and w[0].isupper(): continue
                W.append(f'{l}={a if a is not None else "?"}')
            print(f'[{k}]',s); 
            if W: print('     ',' | '.join(W))
    print('\n2) ROLALT (role replies, built from tiles)'); [print(j,'|',x[3],'|',x[4]) for j,x in enumerate(b['rol']['s'])]
    print('\n3) CIKAN (sentences removed from the long reading, with their surroundings)'); U=b['uzun']
    for i,(p,s) in enumerate(U['cikan']): t=U['p'][p][0]; k=t.index(s); print(f'{i}: …{t[max(0,k-230):k]}【{s}】{t[k+len(s):k+len(s)+200]}…')
    print('   extra sentence:',U['fazla']); print('\n4) ALT (practice sentences: Turkish → sentence | extra tiles | already accepted)')
    for k in(0,1):
        for j,x in enumerate(c['dugum'][k]['madde']+g['madde'][k]):
            H={w.lower() for w in re.findall(r"[\w'-]+",x[0])}; ek=[w for w in dict.fromkeys(' '.join(x[2]).split()) if len(w)>1 and w.lower() not in H]; print(f'{k}.{j}',x[1],'→',re.sub(r'[\[\]]','',x[0]),'|',' '.join(ek) or '-','|',' / '.join(x[4]) if len(x)>4 and x[4] else '-')
        for j,a in enumerate(g['ders'][k]):
            if a[0]=='kur': print(f'g{k}.{j}',a[1],'→',a[2],'|',' '.join(a[3]),'|',' / '.join(a[4]) if len(a)>4 and a[4] else '-')
kel=lambda s:re.sub(r"[.,!?;:“”\"…]",' ',s.lower().replace('’',"'")).split()
def dene(n):
    H=[]; f=B+f'icerik/e{n:02d}.json'
    try: e=json.load(open(f,encoding='utf8'))
    except Exception as x: print(n,'okunamadı',x); return 1
    T,c,g,b=metinler(n)
    if set(e)-{'alt'}!={'n','gloss','rolalt','cikan'} or e['n']!=n: print(n,'alanlar: n gloss rolalt cikan (alt isteğe bağlı)',list(e)); return 1
    say=0
    for k in e['gloss']:
        if k not in [t[0] for t in T]: H.append('bilinmeyen metin '+k)
    for k,L,ek in T:
        P=[s for s,_ in L]; W={w.lower() for s in P for w in re.findall(KEL,s)}; G=e['gloss'].get(k,{}); G2={q.lower() for q in G}
        for w,v in G.items():
            say+=1
            if w.lower() not in W: H.append(f'gloss {k}: “{w}” metinde yok')
            if not v or len(v)>60: H.append(f'gloss {k} {w}: boş ya da uzun')
        for w in W:
            if w not in G2 and anlam(w,ek) is None and not any(re.search(r'\b'+re.escape(w[0].upper()+w[1:])+r'\b',s) for s in P): H.append(f'gloss {k}: “{w}” sözlükte yok, karşılık ver')
    if len(e['rolalt'])!=len(b['rol']['s']): H.append('rolalt sayısı')
    else:
        for x,A in zip(b['rol']['s'],e['rolalt']):
            for a in A:
                if sorted(kel(a))!=sorted(kel(x[3])): H.append('rolalt kelimeleri farklı: '+a)
                if a==x[3]: H.append('rolalt aynı: '+a)
    if len(e['cikan'])!=len(b['uzun']['cikan']): H.append('cikan sayısı')
    for s in e['cikan']:
        if not 25<=len(s)<=190 or re.search(r'[—–]| - |"',s): H.append('cikan nedeni: '+s[:50])
    for k,L in e.get('alt',{}).items():
        if k[0]=='g': z,j=map(int,k[1:].split('.')); a=g['ders'][z][j]; assert a[0]=='kur'; h,ek,var=a[2],a[3],(a[4] if len(a)>4 else [])
        else: z,j=map(int,k.split('.')); x=(c['dugum'][z]['madde']+g['madde'][z])[j]; h=re.sub(r'[\[\]]','',x[0]); ek=' '.join(x[2]).split(); var=x[4] if len(x)>4 else []
        H0=kel(h)+[w for q in ek for w in kel(q)]
        for a in L:
            if a==h or a in var: H.append(f'alt {k} zaten var: {a}')
            for w in set(kel(a)):
                if kel(a).count(w)>H0.count(w): H.append(f'alt {k}: “{w}” parçalarda yok: {a}'); break
    print(f"{n}: gloss {say}, alt {len(e.get('alt',{}))}, HATA {len(H)}"); [print('  ',h) for h in H[:30]]; return len(H)
if __name__=='__main__':
    if sys.argv[1]=='dene': print('TOPLAM HATA',sum(dene(int(a)) for a in sys.argv[2:]))
    else: [dok(int(a)) for a in sys.argv[1:]]
