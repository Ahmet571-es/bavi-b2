"""Kaçış odası denetimi: python3 oda_dene.py N …   |   çözümsüz döküm: python3 oda_dene.py coz N"""
import json,re,sys,os
B='/home/claude/b2/'; sys.path.insert(0,B+'arac')
D='/home/claude/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'
KIM=set('anlat bavi tangle fuzz mina kemal linnet pip flatt crumb'.split()); DUY=set('gul kork kiz uz sas'.split()); DV=set('tas ahsap cini mahzen gemi cadir sahne gok beyaz bahce'.split())
wc=lambda s:len(s.split())
def emo(e):
    k='-'.join(f'{ord(c):x}' for c in e); return any(os.path.exists(D+a+'.webp') for a in(k,k.replace('-fe0f',''),k+'-fe0f'))
kel=lambda s:sorted(re.sub(r"[.,!?;:“”\"…]",' ',s.lower().replace('’',"'")).split())
def dene(n):
    from denetle2 import R
    H=[];U=[]; h=lambda *a:H.append(' '.join(map(str,a)))
    try: x=json.load(open(B+f'icerik/x{n:02d}.json',encoding='utf8'))
    except Exception as e: print(n,'okunamadı',e); return 1
    r=R(n)
    def en(t,y,mx=0):
        if not isinstance(t,str) or t!=t.strip() or not t or '  ' in t: h(y,'İngilizce boş/boşluk'); return
        if re.search(r'\d|[&%$#*_=+<>@]',t): h(y,'rakam/simge:',t[:70])
        if re.search(r'[çğışöüÇĞİŞÖÜ]',t): h(y,'Türkçe harf:',t[:70])
        if mx and wc(t)>mx: h(y,f'uzun {wc(t)}>{mx}:',t[:60])
        r.scan(t,y)
    def tr(t,y):
        if not isinstance(t,str) or not t.strip() or t!=t.strip(): h(y,'Türkçe boş')
    if n not in range(87,145,3): h('bu şehirde oda yok')
    if x['n']!=n: h('n')
    if x['duvar'] not in DV: h('duvar',x['duvar'])
    m=x['motif']; en(m['soz'],'motif'); tr(m['tr'],'motif'); tr(m['adtr'],'motif')
    if not emo(m['e']): h('motif simgesi yok',m['e'])
    if not 10<=x['sure']<=18: h('sure')
    for a,lo,hi in(('giris',4,6),('cikis',18,24) if n==144 else ('cikis',5,8)):
        pass
    for a,lo,hi in(('giris',4,6),('cikis',*( (18,24) if n==144 else (5,8)))):
        if not lo<=len(x[a])<=hi: h(a,'satır sayısı',len(x[a]))
        for q in x[a]:
            if q[0] not in KIM: h(a,'kim',q[0])
            if len(q)>3 and q[3] not in DUY: h(a,'duygu',q[3])
            en(q[1],a,28); tr(q[2],a)
    E=x['esya']; ID=[e['id'] for e in E]; tot=0
    if not 9<=len(E)<=13: h('eşya sayısı',len(E))
    if len(set(ID))!=len(ID): h('aynı id')
    if len({e['e'] for e in E})!=len(E): h('aynı simge iki kez')
    for e in E:
        y=e['id']
        if not emo(e['e']): h(y,'simge Fluent setinde yok',e['e'])
        if not(8<=e['x']<=92 and 14<=e['y']<=88): h(y,'konum',e['x'],e['y'])
        tr(e['adtr'],y); en(e['ad'],y,9)
        if e['tip']=='kilit':
            if not isinstance(e.get('k'),int) or not 0<=e['k']<len(x['kilit']): h(y,'kilit numarası')
        elif e['tip'] in('not','ses','bak'):
            lo,hi={'not':(12,95),'ses':(30,115),'bak':(4,50)}[e['tip']]; en(e['m'],y); tr(e['tr'],y); w=wc(e['m']); tot+=w
            if not lo<=w<=hi: h(y,'kelime sayısı',w,(lo,hi))
            if e['tip']=='ses' and e.get('kim') not in KIM|{'k','e'}: h(y,'ses için kim')
        else: h(y,'tip',e['tip'])
    for i,a in enumerate(E):
        for b in E[:i]:
            if abs(a['x']-b['x'])<15 and abs(a['y']-b['y'])<13: h('çakışıyor',a['id'],b['id'])
    if not 380<=tot<=700: h('eşyalardaki İngilizce toplamı',tot)
    K=x['kilit']; L=len(K)
    if L not in(5,6): h('kilit sayısı',L)
    kn=[e['k'] for e in E if e['tip']=='kilit']
    if sorted(kn)!=list(range(L)): h('her kilide tam bir eşya olmalı',kn)
    if len({k['tur'] for k in K})<5: h('en az 5 farklı kilit türü',[k['tur'] for k in K])
    if K[-1]['tur'] not in('cumle','kelime'): h('son kilit cumle ya da kelime')
    G={e['id'] for e in E if e.get('gizli')}; ac=set()
    if not 2<=len(G)<=5: h('gizli eşya sayısı',len(G))
    TP={e['id']:e for e in E}
    dinle=False; iki=False; tz=0
    for i,k in enumerate(K):
        y=f'kilit{i+1} {k["tur"]}'; en(k['yon'],y,26); tr(k['yontr'],y)
        if len(k['ipucu'])!=3: h(y,'3 ipucu')
        [tr(q,y) for q in k['ipucu']]
        if not 60<=len(k['neden'])<=300: h(y,'neden uzunluğu',len(k['neden']))
        if not k['gerek'] or any(g not in TP for g in k['gerek']): h(y,'gerek',k['gerek'])
        else:
            iki|=len(k['gerek'])>1; dinle|=any(TP[g]['tip']=='ses' for g in k['gerek'])
        for g in k.get('ac',[]):
            if g not in G: h(y,'açılan eşya gizli değil',g)
            ac.add(g)
        if i<L-1 or k.get('cikti'): en(k['cikti'][0],y,30); tr(k['cikti'][1],y)
        t=k['tur']; tuz=k.get('tuzak',{}); tz+=len(tuz)
        try:
            if t=='sayi':
                if not re.fullmatch(r'\d{2,5}',k['c']): h(y,'c')
                if k['c'] in tuz: h(y,'tuzak doğru cevap')
            elif t=='kelime':
                if not 1<=len(k['c'])<=3 or any(not re.fullmatch(r'[a-z]{3,12}',c) for c in k['c']): h(y,'c')
                if set(tuz)&set(k['c']): h(y,'tuzak doğru cevap')
                for e in E:
                    if e['tip'] in('not','ses','bak') and i==L-1 and re.search(r'\b'+k['c'][0]+r'\b',e['m'],re.I): U.append(f'{y}: cevap “{k["c"][0]}” {e["id"]} içinde açıkça yazıyor')
            elif t=='saat':
                a,b=map(int,k['c'].split(':'))
                if not 1<=a<=12 or b%5 or not 0<=b<60: h(y,'c')
                for z in tuz:
                    if not re.fullmatch(r'\d{1,2}:\d\d',z) or z==k['c']: h(y,'tuzak',z)
            elif t=='sira':
                if not 5<=len(k['k'])<=6: h(y,'kart sayısı')
                [ (en(a,y,16),tr(b,y)) for a,b in k['k']]
            elif t=='sec':
                if not 4<=len(k['k'])<=6 or not 0<=k['c']<len(k['k']): h(y,'seçenek')
                for a,b,c in k['k']:
                    if not emo(a): h(y,'simge',a)
                    en(b,y); tr(c,y)
                if str(k['c']) in tuz: h(y,'tuzak')
            elif t=='salter':
                if not 4<=len(k['k'])<=6 or len({q[2] for q in k['k']})!=2 or any(q[2] not in(0,1) for q in k['k']): h(y,'şalterler')
                [ (en(a,y),tr(b,y)) for a,b,_ in k['k']]
            elif t=='esle':
                if not 5<=len(k['k'])<=6 or len({q[0] for q in k['k']})<len(k['k']) or len({q[1] for q in k['k']})<len(k['k']): h(y,'çiftler')
                [ (en(a,y),en(b,y)) for a,b in k['k']]
            elif t=='yalan':
                if len(k['k'])!=4 or not 0<=k['c']<4: h(y,'4 kişi')
                [ (en(b,y,40),tr(c,y)) for _,b,c,*_ in k['k']]
            elif t=='yol':
                w,b=k['g']; 
                if not(4<=w<=6 and 4<=b<=6): h(y,'ızgara 4–6')
                P=[(a,c) for _,a,c in k['nesne']]
                if len(set(P))<len(P) or not 5<=len(P)<=9 or any(not(0<=a<w and 0<=c<b) for a,c in P+[tuple(k['bas']),tuple(k['c'])]): h(y,'nesneler')
                if tuple(k['bas']) in P or k['yuz'] not in 'nesw': h(y,'başlangıç/yön')
                for e,_,_ in k['nesne']:
                    if not emo(e): h(y,'simge',e)
            elif t=='cumle':
                en(k['c'],y); 
                for a in k.get('alt',[]):
                    if kel(a)!=kel(k['c']): h(y,'alt aynı kelimelerden değil')
                if not 1<=len(k.get('ek',[]))<=4: h(y,'ek 1–4')
            else: h(y,'tür')
        except Exception as e: h(y,'biçim',repr(e))
    if G-ac: h('gizli ama hiç açılmıyor',G-ac)
    # çözülebilirlik
    ac2=set(ID)-G; coz=set(); de=True
    while de:
        de=False
        for i,k in enumerate(K):
            if i in coz or (i==L-1 and len(coz)<L-1): continue
            ob=[e['id'] for e in E if e['tip']=='kilit' and e['k']==i]
            if ob and ob[0] in ac2 and set(k['gerek'])<=ac2: coz.add(i); ac2|=set(k.get('ac',[])); de=True
    if len(coz)<L: h('çözülemiyor, açılmayan kilitler',set(range(L))-coz)
    if not dinle: h('en az bir kilit dinlemeyle çözülmeli')
    if not iki: h('en az bir kilit iki eşya istemeli')
    if not tz: h('hiç tuzak açıklaması yok')
    un=sorted(r.un); 
    if un: U.append('öğretilmemiş: '+', '.join(un))
    print(f'--- oda {n} HATA {len(H)} UYARI {len(U)} (eşya metni {tot} kelime, türler {" ".join(k["tur"] for k in K)})'); [print('  HATA',q) for q in H]; [print('  UYARI',q) for q in U]; return len(H)
if __name__=='__main__':
    if sys.argv[1]=='coz':
        import random
        x=json.load(open(B+f'icerik/x{int(sys.argv[2]):02d}.json',encoding='utf8')); print('ROOM',x['ad']); [print(' ',q[0],':',q[1]) for q in x['giris']]
        for e in x['esya']: print(f"[{e['id']}] {e['e']} {e['ad']}"+(' (hidden at first)' if e.get('gizli') else '')+(f"  → LOCK {e['k']+1}" if e['tip']=='kilit' else f"  ({e['tip']}): {e['m']}"))
        for i,k in enumerate(x['kilit']):
            print(f"LOCK {i+1} type {k['tur']}: {k['yon']}")
            if k['tur']=='sira': q=k['k'][:]; random.shuffle(q); [print('    card:',a) for a,_ in q]
            elif k['tur'] in('sec',): [print(f'    {j}:',a,b) for j,(a,b,_) in enumerate(k['k'])]
            elif k['tur']=='yalan': [print(f'    {j}:',a,'says:',b) for j,(a,b,*_) in enumerate(k['k'])]
            elif k['tur']=='salter': [print('    switch:',q[0]) for q in k['k']]
            elif k['tur']=='esle': R1=[q[1] for q in k['k']]; random.shuffle(R1); print('    left:',[q[0] for q in k['k']],'right:',R1)
            elif k['tur']=='yol': print('    map',k['g'],'objects',k['nesne'],'start',k['bas'],'facing',k['yuz'])
            elif k['tur']=='cumle': q=k['c'].split()+k['ek']; random.shuffle(q); print('    tiles:',q)
            if k.get('cikti'): print('    when opened:',k['cikti'][0],'→ appears:',k.get('ac',[]))
    else: print('TOPLAM HATA',sum(dene(int(a)) for a in sys.argv[1:]))
