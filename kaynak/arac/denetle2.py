"""Sürüm 2 içerik denetimi: python3 denetle2.py g|m|b [şehirler]"""
import sys,json,re,os
sys.argv,ARG=[sys.argv[0]],sys.argv[1:]
sys.path.insert(0,'/home/claude/b2/arac')
import denetle as D0
from denetle import H,W,LV,FUNC,lem,toks,wc,BAD,B
OB=json.load(open(B+'dagitim/obek.json')) if os.path.exists(B+'dagitim/obek.json') else {}
TRH='çğışöüÇĞİŞÖÜ'
def yukle(t,n): return json.load(open(B+f'icerik/{t}{n:02d}.json',encoding='utf8'))
class R:
    def __init__(s,n):
        s.n=n; s.E=[]; s.U=[]; x=H[n-1]; s.lv=x['lv']; s.L={'A1':1,'A2':2,'B1':3,'B2':4}[s.lv]; s.kn=set(FUNC)
        for i in range(1,n+1):
            for w in W.get(str(i),[])+OB.get(str(i),[]): s.kn|={p.lower() for p in re.split(r'[\s-]',w)}|{w.lower()}
        s.ad={p.lower() for y in H for p in toks(y['en'])}|set('bavi tangle fuzz mina kemal snip pip lady hush flatt crumb linnet ada mr captain'.split()); s.gl={}; s.un={}
    def e(s,*a): s.E.append(' '.join(map(str,a)))
    def u(s,*a): s.U.append(' '.join(map(str,a)))
    def scan(s,t,yer):
        t=t.replace('[','').replace(']','')
        for m in re.finditer(r"[A-Za-zÀ-ÿçğıöşüÇĞİÖŞÜ]+(?:-[A-Za-z]+)*",t.replace('’',"'")):
            w=m[0]; tl=w.lower()
            if any(c in tl for c in 'çğışöü'): continue
            fam=set(lem(tl))
            for q in tl.split('-'): fam|=lem(q)
            if '-' in tl and all(lem(q)&s.kn for q in tl.split('-')): continue
            if fam&s.kn or tl in s.ad or tl in s.gl or fam&set(s.gl): continue
            on=t[:m.start()].rstrip()
            if w[0].isupper() and on and on[-1] not in '.?!:"“': s.ad.add(tl); continue
            s.un.setdefault(tl,set()).add(yer)
    def en(s,t,yer,isaret=False,tara=True):
        if not isinstance(t,str) or not t or t!=t.strip() or '  ' in t: s.e(yer,'İngilizce boş ya da boşluk hatası:',repr(t)); return
        if re.search(r'[&%$€£#*_=+<>@]|\d',t) : s.e(yer,'simge/rakam:',t[:90])
        if BAD.search(t): s.e(yer,'uygunsuz kelime:',t[:90])
        if not isaret and t[-1] not in '.?!"”…': s.e(yer,'noktasız:',t[:90])
        if t.count('[')!=t.count(']'): s.e(yer,'parantez:',t[:90])
        if tara: s.scan(t,yer)
    def tr(s,t,yer,mx=0):
        if not isinstance(t,str) or not t or t!=t.strip(): s.e(yer,'Türkçe boş ya da boşluklu:',repr(t)); return
        if mx and len(t)>mx: s.u(yer,f'uzun ({len(t)}>{mx}):',t[:70])
        if BAD.search(t): s.e(yer,'uygunsuz')
    def sec(s,L,n,yer):
        if not isinstance(L,list) or len(L)!=n or len({str(q).lower().strip() for q in L})!=n: s.e(yer,'seçenekler:',L)
    def bitir(s,bas):
        hard={w:p for w,p in s.un.items() if min([LV.get(q,5) for q in lem(w)])>s.L}; easy={w:p for w,p in s.un.items() if w not in hard}
        f=lambda d:', '.join(f"{w}<{sorted(p)[0]}>" for w,p in sorted(d.items()))
        if hard: s.u('SEVİYENİN ÜSTÜNDE, öğretilmemiş:',f(hard))
        if easy: s.u(f'öğretilmemiş ama seviyeye uygun ({len(easy)}):',f(easy))
        print(f'--- {bas} şehir {s.n} {H[s.n-1]["ad"]} [{s.lv}] HATA {len(s.E)} UYARI {len(s.U)}'); [print('  HATA',q) for q in s.E]; [print('  UYARI',q) for q in s.U]; return len(s.E)
SM={'A1':10,'A2':13,'B1':15,'B2':19}
hd=lambda t:re.findall(r'\[([^\]]+)\]',t)
norm=lambda t:re.sub(r'\s+',' ',re.sub(r"[^\w' ]",' ',t.replace('[','').replace(']','').replace('’',"'").lower())).strip()
def madde(r,m,g,gor):
    if len(m) not in(4,5): r.e(g,'madde alan sayısı',m[0]); return
    t=hd(m[0])
    if len(t)!=1: r.e(g,'tek [hedef] olmalı:',m[0]); return
    r.sec([t[0],*m[2]],4,g+' '+m[0]); r.en(m[0],g); r.tr(m[1],g); r.tr(m[3],g+' neden',125)
    if wc(m[0])>SM[r.lv]: r.u(g,'uzun',wc(m[0]),m[0])
    k=norm(m[0]); 
    if k in gor: r.e(g,'aynı cümle daha önce var:',m[0])
    gor.add(k)
    if len(m)==5:
        for a in m[4]:
            if sorted(norm(a).split())!=sorted(norm(m[0]).split()): r.e(g,'alternatif aynı kelimelerden değil:',a)
def g(n):
    r=R(n); c=yukle('g',n); o=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8')); gor={norm(m[0]) for d in o['dugum'] for m in d['madde']}|{norm(q[4]) for q in o['kelime']}
    for a in('ders','madde','bosluk','don','ayir'):
        if len(c.get(a,[]))!=2: r.e(a,'iki düğüm için olmalı'); return r.bitir('ders')
    for z,D in enumerate(c['ders']):
        y=f'ders{z+1}'; T=[q[0] for q in D]
        if not 12<=len(D)<=16: r.e(y,'adım sayısı',len(D))
        if T[-1]!='ozet' or T.count('ozet')!=1: r.e(y,'son adım özet olmalı')
        if 'kesfet' not in T: r.e(y,'keşfet yok')
        if T.count('sor')<3: r.e(y,'en az 3 sor')
        if 'durum' not in T: r.u(y,'durum yok')
        dl=[q[3] for q in D if q[0]=='dolasik']
        if True not in dl or False not in dl: r.e(y,'dolasik: bir doğru bir yanlış olmalı')
        if T.count('kur')<2: r.e(y,'en az 2 kur')
        for j,q in enumerate(D):
            p=f'{y}.{j+1} {q[0]}'
            try:
                if q[0]=='anlat':
                    r.tr(q[1],p,240); O=q[2] if len(q)>2 else []
                    if len(O)>3: r.e(p,'en çok 3 örnek')
                    for a,b in O: r.en(a,p,True); r.tr(b,p)
                elif q[0]=='tablo':
                    r.tr(q[1],p); k=len(q[2])
                    if not 2<=k<=3 or not 2<=len(q[3])<=6 or any(len(s)!=k for s in q[3]): r.e(p,'sütun/satır')
                elif q[0]=='kesfet':
                    r.tr(q[1],p,140); [ (r.en(a,p,True),r.tr(b,p)) for a,b in q[2]]; r.sec(q[3],3,p); r.tr(q[4],p,220)
                    if not 2<=len(q[2])<=4: r.e(p,'örnek sayısı')
                elif q[0]=='sor':
                    t=hd(q[1])
                    if len(t)!=1: r.e(p,'tek [cevap]')
                    r.en(q[1],p); r.tr(q[2],p); r.sec([*t,*[a for a,_ in q[3]]],3,p); [r.tr(b,p,170) for _,b in q[3]]; r.tr(q[4],p,170)
                elif q[0]=='durum':
                    r.tr(q[1],p,170); r.sec([a for a,_ in q[2]],2,p); [ (r.en(a,p),r.tr(b,p)) for a,b in q[2]]; r.tr(q[3],p,220)
                elif q[0]=='dolasik':
                    r.en(q[1],p,tara=q[3]); r.tr(q[2],p); r.en(q[4],p); r.tr(q[5],p,200)
                    if not isinstance(q[3],bool) or (q[3] is True)!=(norm(q[1])==norm(q[4])): r.e(p,'doğru/yanlış ile düzeltme uyuşmuyor')
                elif q[0]=='kur':
                    r.tr(q[1],p); r.en(q[2],p); 
                    if not isinstance(q[3],list) or len(q[3])>3 or not isinstance(q[4],list): r.e(p,'ek parça/alternatif')
                    if set(x.lower() for x in q[3])&set(norm(q[2]).split()): r.u(p,'fazla parça cümlede de var:',q[3])
                elif q[0]=='ozet':
                    if not 2<=len(q[1])<=4 or not 2<=len(q[2])<=4: r.e(p,'2-4 kural, 2-4 örnek')
                    [r.tr(a,p,110) for a in q[1]]; [(r.en(a,p,True),r.tr(b,p)) for a,b in q[2]]
                else: r.e(p,'bilinmeyen tür')
            except Exception as ex: r.e(p,'biçim:',ex)
    for z,M in enumerate(c['madde']):
        if len(M)!=20: r.e(f'madde{z+1}','20 olmalı',len(M))
        for m in M: madde(r,m,f'madde{z+1}',gor)
    bl={'A1':(38,65),'A2':(55,88),'B1':(85,130),'B2':(110,175)}[r.lv]; bn=8 if r.lv=='B2' else 6
    for z,b in enumerate(c['bosluk']):
        y=f'bosluk{z+1}'; nn=[int(v) for v in re.findall(r'\{(\d)\}',b['t'])]
        if nn!=list(range(1,bn+1)) or len(b['b'])!=bn: r.e(y,f'{bn} boşluk sırayla olmalı',nn)
        for q in b['b']: r.sec(q,3,y)
        t=re.sub(r'\{(\d)\}',lambda m:b['b'][int(m[1])-1][0] if int(m[1])<=len(b['b']) else '',b['t']); r.en(re.sub(r'\s+',' ',t),y); r.tr(b['tr'],y); r.tr(b['ad'],y)
        if not bl[0]<=wc(t)<=bl[1]: r.u(y,'uzunluk',wc(t),bl)
    for z,X in enumerate(c['don']):
        if len(X)!=3: r.e(f'don{z+1}','3 olmalı')
        for a,b,i,*w in X:
            r.en(a,'don'); r.en(b,'don'); r.tr(i,'don',90)
            if w and (n<85 or len(w)>1 or not isinstance(w[0],list) or any(not isinstance(q,str) or q==b for q in w[0])): r.e('don 4. alan başka doğru cevaplar listesi olmalı',a)
    for z,A in enumerate(c['ayir']):
        y=f'ayir{z+1}'; r.tr(A['yon'],y,60); k=len(A['sepet'])
        if k not in(2,3): r.e(y,'2-3 sepet')
        if len(A['k'])!=12 or len({a.lower() for a,_ in A['k']})!=12: r.e(y,'12 farklı parça olmalı',len(A['k']))
        for i in range(k):
            if sum(b==i for _,b in A['k'])<3: r.e(y,'her sepette en az 3')
        if any(b not in range(k) for _,b in A['k']): r.e(y,'sepet numarası')
        for a,_ in A['k']:
            if wc(a)>6: r.u(y,'uzun parça',a)
    return r.bitir('ders')
FON=set('sokak meydan deniz gemi tren ucak havaalani muze pazar lokanta otel ev orman dag col kar ofis okul laboratuvar kutuphane gece magara stadyum tiyatro hastane fabrika istasyon iskele ates kopru park'.split()); SAP=set('polis asci kaptan baret hasir kasket'.split()); OZ=SAP|set('yasli cocuk gozluk'.split()); SESF=set('kapi gulme makas patlama kosma zil su ruzgar'.split()); KIM=set('anlat bavi tangle fuzz mina kemal snip pip'.split()); KIM3=set('flatt crumb linnet'.split()); DUY=set('gul kork kiz uz sas'.split())
def m(n):
    r=R(n); c=yukle('m',n); r.gl={k.lower():1 for k in c.get('sozluk',{})}; r.gl.update({p:1 for k in list(r.gl) for p in re.split(r'[\s-]',k)}); kim=KIM|(KIM3 if n>84 else set())|{a for a,*_ in c['yeni']}; r.ad|={p.lower() for a in kim for p in a.split()}
    if any(g not in('k','e') for _,g,*_ in c['yeni']): r.e('yeni kişi cinsiyeti k/e')
    for a,_,*z in c['yeni']:
        o=z[0].split() if z else []
        if len(z)>1 or (z and not o) or set(o)-OZ or len(set(o))!=len(o) or len(set(o)&SAP)>1: r.e('yeni kişi görünümü:',a,z)
    if c['fon'] not in FON: r.e('fon',c['fon'])
    for a in('ad','adtr','yer','ozet','merak'): r.tr(c[a],a,170)
    ns=0;ni=0
    for j,q in enumerate(c['s']):
        p=f'satır{j+1}'
        try:
            if q[0]=='fon':
                if q[1] not in FON: r.e(p,'fon',q[1])
            elif q[0]=='ses':
                if q[2] not in SESF: r.e(p,'ses efekti',q[2])
            elif q[0]=='?':
                ns+=1; r.tr(q[1],p,110)
                if len(q[2])!=3 or len(q[2][0])!=2 or any(len(a)!=5 for a in q[2][1:]): r.e(p,'üç seçenek: [en,tr] ve iki [en,tr,kim,en,tr]'); continue
                r.sec([a[0] for a in q[2]],3,p)
                for a in q[2]:
                    r.en(a[0],p); r.tr(a[1],p)
                    if len(a)==5:
                        if a[2] not in kim: r.e(p,'kim',a[2])
                        r.en(a[3],p); r.tr(a[4],p)
            else:
                ni+=1
                if q[0] not in kim: r.e(p,'konuşan bilinmiyor:',q[0])
                if len(q)>3 and q[3] not in DUY: r.e(p,'duygu',q[3])
                r.en(q[1],p); r.tr(q[2],p)
                if wc(q[1])>{'A1':12,'A2':16,'B1':22,'B2':30}[r.lv]: r.u(p,'uzun satır',wc(q[1]),q[1][:60])
        except Exception as ex: r.e(p,'biçim:',ex)
    al={'A1':(13,20),'A2':(17,24),'B1':(21,29),'B2':(25,35)}[r.lv]
    if not al[0]<=ni<=al[1]: r.e('satır sayısı',ni,al)
    if not 3<=ns<=4: r.e('? sayısı',ns)
    if len(c['soru'])!=4: r.e('4 soru olmalı')
    for q in c['soru']: r.sec(q[1],3,'soru '+q[0]); r.tr(q[2],'soru')
    return r.bitir('macera')
def b(n):
    r=R(n); c=yukle('b',n); ust=r.lv in('B1','B2'); r.gl={k.lower():1 for k in c.get('uzun',{}).get('sozluk',{})}; r.gl.update({p:1 for k in list(r.gl) for p in re.split(r'[\s-]',k)})
    d=c['dinleme']; t=' '.join(q[1] for q in d['s']); al={'A1':(42,80),'A2':(85,132),'B1':(180,255),'B2':(275,390) if n<85 else (330,440)}[r.lv]; r.ad|={p.lower() for a,_ in d['kim'] for p in toks(a)}|{p.lower() for p in toks(c['rol']['kim'][0])}
    if not al[0]<=wc(t)<=al[1]: r.e('dinleme uzunluğu',wc(t),al)
    if any(g not in('k','e') for _,g in d['kim']): r.e('dinleme cinsiyet')
    for i,a,z in d['s']:
        if i>=len(d['kim']): r.e('dinleme konuşan',i)
        r.en(a,'dinleme'); r.tr(z,'dinleme')
        if wc(a)>50: r.u('dinleme satırı uzun',wc(a))
    ks={'A1':4,'A2':4,'B1':5,'B2':6}[r.lv]
    if len(d['soru'])!=ks: r.e('dinleme soru sayısı',len(d['soru']),ks)
    for q in d['soru']: r.sec(q[1],3,'dinleme '+q[0]); r.tr(q[2],'dinleme')
    if len(d['not'])!=(4 if ust else 3): r.e('not sayısı',len(d['not']))
    for a,z in d['not']:
        if a.count('____')!=1: r.e('not: tek ____ olmalı',a)
        if norm(z) not in norm(t) or not 1<=wc(z)<=3: r.e('not cevabı kayıtta aynen yok ya da uzun:',z)
    o=c['rol']; kt={'A1':4,'A2':5,'B1':6,'B2':6}[r.lv]
    if len(o['s'])!=kt: r.e('rol tur sayısı',len(o['s']),kt)
    for q in o['s']:
        if len(q)!=6: r.e('rol alan sayısı',q[0]); continue
        r.en(q[0],'rol'); r.tr(q[1],'rol'); r.tr(q[2],'rol',130); r.en(q[3],'rol'); r.tr(q[4],'rol')
        if not 1<=len(q[5])<=5 or any(norm(w) not in norm(q[3]) for w in q[5]): r.e('rol anahtar kelime model cevapta yok:',q[5],q[3])
    if len(c['kalip'])!=5: r.e('kalıp 5 olmalı')
    if ust:
        x=o['uzun']; al={'B1':(60,100),'B2':(100,155)}[r.lv]
        if not al[0]<=wc(x['ornek'])<=al[1]: r.e('uzun konuşma örneği',wc(x['ornek']),al)
        r.en(x['ornek'],'uzun konuşma'); r.tr(x['tr'],'uzun konuşma')
        if len(x['kalip'])!=4 or not 3<=len(x['plan'])<=4: r.e('uzun konuşma plan/kalıp')
        y=c['uzunyazi']; al={'B1':(95,140),'B2':(150,205) if n<85 else (165,225)}[r.lv]
        if y['en_az']!={'B1':90,'B2':140 if n<85 else 160}[r.lv]: r.e('uzunyazi en_az')
        if not al[0]<=wc(y['ornek'])<=al[1]: r.e('uzun yazı örneği',wc(y['ornek']),al)
        if len(y['kalip'])!=8 or len(y['sart'])!=3: r.e('uzunyazi kalıp 8, şart 3')
        for q in y['sart']:
            if q.lower() not in y['ornek'].lower(): r.e('uzunyazi örneğinde yok:',q)
        r.scan(y['ornek'],'uzunyazi')
        v=c['uzun']; tot=sum(wc(p[0]) for p in v['p']); al={'B1':(300,430),'B2':(510,700) if n<85 else (620,800)}[r.lv]
        if not al[0]<=tot<=al[1]: r.e('uzun okuma',tot,al)
        for a,z in v['p']: r.en(a,'uzun okuma'); r.tr(z,'uzun okuma')
        if len(v['soru'])!=6: r.e('uzun okuma 6 soru')
        lon=0
        for q in v['soru']:
            r.sec(q[1],4,'uzun '+q[0]); r.tr(q[2],'uzun soru'); lon+=len(q[1][0])>1.25*max(map(len,q[1][1:]))
        if lon>=3: r.u('doğru şık çoğunda en uzunu',lon)
        if len(v['cikan'])!=4 or len({i for i,_ in v['cikan']})<3: r.e('cikan: 4 cümle, en az 3 ayrı paragraf')
        for i,z in v['cikan']:
            if v['p'][i][0].count(z)!=1: r.e('çıkan cümle paragrafta aynen yok:',z[:70])
            if i==0 and v['p'][0][0].startswith(z): r.e('ilk cümle çıkarılamaz')
        r.en(v['fazla'],'fazla')
        if n>84:
            if 'obek' in c: r.e('85 ve sonrasında obek olmaz')
            return r.bitir('beceri')
        K=c['obek']; w=OB.get(str(n),[])
        if [k[0] for k in K]!=w: r.e('ek kelimeler listeyle aynı değil:',[a for a,z in zip([k[0] for k in K],w) if a!=z][:4],len(K),len(w))
        gt=set()
        for k in K:
            if len(k) not in(7,8): r.e(k[0],'alan sayısı'); continue
            if len(k)==8 and (not isinstance(k[7],list) or [q for q in k[7] if q not in w and q not in W[str(n)]]): r.e(k[0],'8. alan bu şehrin kelimelerinden olmalı:',k[7])
            if k[1].lower() in gt: r.e('aynı Türkçe:',k[1])
            gt.add(k[1].lower()); t=hd(k[4])
            if k[2] not in tuple('fiszbk'): r.e(k[0],'tür',k[2])
            if len(t)!=1: r.e(k[0],'tek [hedef]'); continue
            r.sec([t[0],*k[6]],4,k[0]); r.en(k[4],'ek:'+k[0]); r.tr(k[5],k[0])
            if wc(k[4])>(15 if r.lv=='B1' else 18): r.u(k[0],'uzun cümle',wc(k[4]))
    return r.bitir('beceri')
def v(n):
    r=R(n); c=yukle('v',n); p=c['panel']; q=c['esle']; r.gl={k.lower():1 for k in q.get('sozluk',{})}; r.gl.update({p2:1 for k in list(r.gl) for p2 in re.split(r'[\s-]',k)})
    k=p['kim']; r.ad|={x.lower() for a,*_ in k for x in toks(a)}|{x.lower() for a,*_ in q['metin'] for x in toks(a)}
    if not 3<=len(k)<=5 or any(g not in('k','e') for _,g,*_ in k) or len({a for a,*_ in k})!=len(k): r.e('panel: 3–5 farklı kişi, cinsiyet k/e')
    t=' '.join(x[1] for x in p['s']); 
    if not 430<=wc(t)<=590: r.e('panel uzunluğu',wc(t),(450,560))
    if {x[0] for x in p['s']}!=set(range(len(k))): r.e('panel: herkes konuşmalı')
    for i,a,z in p['s']:
        r.en(a,'panel'); r.tr(z,'panel')
        if wc(a)>58: r.e('panel satırı uzun',wc(a),a[:50])
    for a in('tur','ad','adtr','durum'): r.tr(p[a],'panel '+a,150)
    if len(p['kimdi'])!=7: r.e('kimdi 7 olmalı',len(p['kimdi']))
    if {x[1] for x in p['kimdi']}!=set(range(len(k))): r.e('kimdi: her konuşan en az bir kez')
    for a,i,z in p['kimdi']: r.en(a,'kimdi'); r.tr(z,'kimdi',170)
    if len(p['soru'])!=4: r.e('panel 4 soru')
    lon=0
    for x in p['soru']: r.sec(x[1],3,'panel '+x[0]); r.tr(x[2],'panel soru',170); r.scan(x[0]+' '+' '.join(x[1]),'panel soru'); lon+=len(x[1][0])>1.25*max(map(len,x[1][1:]))
    if lon>=3: r.u('panel: doğru şık çoğunda en uzunu',lon)
    if len(p['yakala'])!=5: r.e('yakala 5 olmalı')
    for a,z in p['yakala']:
        if norm(a) not in norm(t): r.e('yakala kayıtta aynen yok:',a)
        r.tr(z,'yakala',110)
    if len(q['metin'])!=4: r.e('esle 4 metin')
    for a in('tur','ad','adtr','giris'): r.tr(q[a],'esle '+a,150)
    for a,b2,z in q['metin']:
        r.en(b2,'esle '+a); r.tr(z,'esle '+a)
        if not 95<=wc(b2)<=155: r.e('esle metin uzunluğu',a,wc(b2),(110,140))
    if len(q['soru'])!=8: r.e('esle 8 soru',len(q['soru']))
    say=[sum(x[1]==i for x in q['soru']) for i in range(4)]
    if min(say)<1 or max(say)>3 or sum(say)!=len(q['soru']): r.e('esle dağılımı',say)
    for a,i,z in q['soru']: r.en(a,'esle soru'); r.tr(z,'esle soru',170)
    return r.bitir('panel ve eşleştirme')
if __name__=='__main__':
    f={'g':g,'m':m,'b':b,'v':v}[ARG[0]]; t=0
    for n in ([int(v) for v in ARG[1:]] or range(1,145)):
        if not os.path.exists(B+f'icerik/{ARG[0]}{n:02d}.json'): print('yok',ARG[0],n); t+=1; continue
        try: t+=f(n)
        except Exception as ex: import traceback; t+=1; print('şehir',n,'dosya okunamadı ya da eksik alan:',repr(ex)); traceback.print_exc(limit=-2)
    print('TOPLAM HATA',t)
