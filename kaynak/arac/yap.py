#!/usr/bin/env python3
"""İçerikten (icerik/cNN.json) yayın klasörünü (site/) kurar. Eksik şehir varsa --taslak ile yalnız hazır olanlarla kurar."""
import json,os,re,sys,glob,hashlib,shutil,subprocess,collections
B='/home/claude/b2/'; sys.path.insert(0,B+'arac'); sys.path.insert(0,'/home/claude/kb-src/kaynak')
from mufredat import hepsi
URL='https://ahmet571-es.github.io/bavi-b2/'
SITE=B+'site/'; H=hepsi(); taslak='--taslak' in sys.argv
os.makedirs(SITE,exist_ok=True)
for d in 'vsfhi': os.makedirs(SITE+d,exist_ok=True)
var=[x for x in H if os.path.exists(B+f"icerik/c{x['n']:02d}.json")]
if len(var)<len(H) and not taslak: sys.exit('eksik şehir var')
# okunus onbellegi
OP=B+'veri_okunus2.json'; OK=json.load(open(OP)) if os.path.exists(OP) else {}
import fonem as FN
def okunus(w,tip=''):
    a=f'{w}|{tip}'
    if a in OK: return OK[a]
    import okunus as o
    o.TR_C['θ']='th'; o.TR_C['ð']='dh'
    r=[]
    for p in FN.fonem(w,tip,1).split(' '):
        h,v=o.tr_from_espeak(p)[:2]; r.append(''.join(f'<u>{x}</u>' if (i==v and len(h)>1) else x for i,x in enumerate(h)))
    OK[a]=' '.join(r); return OK[a]
EN={}
def emoji_dosya(e):
    k='-'.join(f'{ord(c):x}' for c in e); D='/home/claude/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'
    for a in (k,k.replace('-fe0f',''),k+'-fe0f'):
        if os.path.exists(D+a+'.webp'): return D+a+'.webp',a
    return None,None
YAS={}
for f in glob.glob(B+'yasak/*.json'): YAS.update(json.load(open(f,encoding='utf8')))
SEH=[];SOZ={};mid=collections.Counter();low=collections.Counter(); EMX=set()
def tum(c):
    for k in c['kelime']: yield k[4]
    for d in c['dugum']:
        for m in d['madde']: yield m[0]
        for a,b,*_ in d['don']: yield a; yield b
    for l in c['konusma']['s']: yield l[1]
    for p in c['okuma']['p']: yield p[0]
from PIL import Image
VN=[v['n'] for v in var]
for x in H:
    n=x['n']; m0=n if n in VN else min(VN,key=lambda v:abs(v-n)); c=json.load(open(B+f'icerik/c{m0:02d}.json',encoding='utf8')); i=n-1
    for s in tum(c):
        t=s.replace('[','').replace(']',''); 
        for m in re.finditer(r"(?<![.!?:“\"] )(?<!^)\b([A-Z][a-zçğıöşü]+)",t): mid[m[1]]+=1
        for m in re.finditer(r"\b([a-z]+)\b",t): low[m[1]]+=1
    K=[]
    for k in c['kelime']:
        K.append([k[0],k[1],k[2],k[3],okunus(k[0],k[2]),k[4],k[5],k[6]]+([YAS[str(n)][k[0]]] if YAS.get(str(n),{}).get(k[0]) else [])); SOZ.setdefault(k[0].lower(),k[1])
    D=[{'a':d['ad'],'q':d['soru'],'c':[{q:z for q,z in(('b',e['b']),('m',e['m']),('o',e['o']),('y',e.get('y'))) if z} for e in d['kart']],'m':d['madde'],'x':d['don']} for d in c['dugum']]
    s=c['konusma']; o=c['okuma']; y=c['yazma']; h=c['hatira']
    dosya,ad=emoji_dosya(h['e'])
    if not dosya: print('simge yok:',n,h['e']); dosya,ad=emoji_dosya('🧳')
    im=Image.open(dosya).convert('RGBA'); im.thumbnail((132,132)); im.save(SITE+f'h/{ad}.webp',quality=82,method=6)
    ixf=B+f'ses/ix{i}.json'; ix=json.load(open(ixf)) if os.path.exists(ixf) else {'k':[0]*80,'d':[],'e':{},'el':[]}
    E2={}
    TL='gmbv' if m0>84 else 'gmb'
    for t in TL:
        f=B+f'icerik/{t}{m0:02d}.json'
        E2[t]=json.load(open(f,encoding='utf8')) if os.path.exists(f) else None
    if not all(E2.values()):
        if not taslak: sys.exit(f'{n}. şehrin yeni içeriği eksik')
        for t in TL:
            if E2[t]: continue
            YD=[v for v in (range(85,145) if t=='v' else range(1,145)) if os.path.exists(B+f'icerik/{t}{v:02d}.json') and H[v-1]['lv'][0]==x['lv'][0]] or [v for v in range(1,145) if os.path.exists(B+f'icerik/{t}{v:02d}.json')]; E2[t]=json.load(open(B+f'icerik/{t}{min(YD,key=lambda v:abs(v-n)):02d}.json',encoding='utf8'))
    G,M2,B2=E2['g'],E2['m'],E2['b']
    for z,d in enumerate(D): d['m']=d['m']+G['madde'][z]; d['x']=d['x']+G['don'][z]
    # cila: bağlama göre sözlük, başka doğru cevaplar, konuya uygun yanlış cevaplar
    EY=B+f'icerik/e{m0:02d}.json'; CI=json.load(open(EY,encoding='utf8')) if os.path.exists(EY) else None
    if not CI:
        if not taslak: sys.exit(f'{n}. şehrin cilası eksik')
        CI={'gloss':{},'rolalt':[],'cikan':[],'alt':{}}
    CI.setdefault('rolyan',{}); CI.setdefault('donalt',{})
    PR=json.load(open(B+f'icerik/p{m0:02d}.json',encoding='utf8')) if os.path.exists(B+f'icerik/p{m0:02d}.json') else None
    for q,L in CI['donalt'].items(): z,j=map(int,q.split('.')); D[z]['x'][j]=list(D[z]['x'][j][:3])+[L]
    for j,L in enumerate(CI['rolalt']):
        if L: B2['rol']['s'][j]=list(B2['rol']['s'][j][:6])+[L]
    # açıklamalar (f dosyası): neden yanlış, dokunulan kelimenin buradaki anlamı, başka doğru cevaplar, acemi için yakın çeviri
    F=json.load(open(B+f'icerik/f{m0:02d}.json',encoding='utf8')) if os.path.exists(B+f'icerik/f{m0:02d}.json') else None
    if F and m0>84: F={**F,'gloss':{},'cikan':CI.get('cikan') or [''],'alt':CI.get('alt',{})}; F['cikan']=(F['cikan']+['']*4)[:4]
    if F:
        for q,z in F['gloss'].items(): CI['gloss'].setdefault(q,{}).update(z)
        for q,z in F['kur'].items():
            a,b=map(int,q.split('.')); A=G['ders'][a][b]; A[4:]=[(A[4] if len(A)>4 else [])+F.get('alt',{}).get('g'+q,[]),z]
        for z in(0,1): G['bosluk'][z]['n']=F['bosluk'][z]
        if B2.get('uzun'):
            for j,z in enumerate(F['cikan']): B2['uzun']['cikan'][j]=B2['uzun']['cikan'][j][:2]+[z]
        for q,z in F['don'].items():
            a,b=map(int,q.split('.')); X=list(D[a]['x'][b]); D[a]['x'][b]=X[:3]+[X[3] if len(X)>3 else [],z]
        for q,z in F.get('alt',{}).items():
            if q[0]=='g': continue
            a,b=map(int,q.split('.')); X=list(D[a]['m'][b]); D[a]['m'][b]=X[:4]+[(X[4] if len(X)>4 else [])+z]
        for q,z in F.get('trm',{}).items():
            if '.' in q: a,b=map(int,q.split('.')); M2['s'][a][2][b][1]=z
            else: M2['s'][int(q)][2]=z
    elif not taslak: sys.exit(f'{n}. şehrin açıklamaları eksik')
    AY=json.load(open(B+f'icerik/h{m0:02d}.json',encoding='utf8'))['ayir'] if os.path.exists(B+f'icerik/h{m0:02d}.json') else None
    if AY:
        for z,L in enumerate(AY):
            for j,t in enumerate(L): G['ayir'][z]['k'][j]=G['ayir'][z]['k'][j][:2]+[t]
    s['rol']=[[j,CI['rolyan'].get(str(j),w)] for j,w in s['rol']]
    for q in B2.get('obek',[]): K.append([q[0],q[1],q[2],q[3],okunus(q[0],q[2]),q[4],q[5],q[6]]+([q[7]] if len(q)>7 and q[7] else [])); SOZ.setdefault(q[0].lower(),q[1])
    XF=B+f'icerik/x{n:02d}.json'; XO=json.load(open(XF,encoding='utf8')) if os.path.exists(XF) else None
    if n>84 and n%3==0 and not XO and not taslak: sys.exit(f'{n}. şehrin kaçış odası eksik')
    if XO:
        for q in XO['esya']: EMX.add(q['e'])
        EMX.add(XO['motif']['e']); [EMX.add(z[0]) for q in XO['kilit'] if q['tur']=='sec' for z in q['k']]; [EMX.add(z[0]) for q in XO['kilit'] if q['tur']=='yol' for z in q['nesne']]
    ustL={'g':{'ders':G['ders'],'bosluk':G['bosluk'],'ayir':G['ayir']},'v':{a:M2.get(a) for a in('ad','adtr','fon','yer','ozet','yeni','s','soru','merak','sozluk')},'b':{a:b for a,b in B2.items() if a not in('n','obek')}}
    R={'k':K,'d':D,'s':{'a':s['ad'],'y':s['yer'],'w':s['kim'],'s':s['s'],'r':s['rol'],'q':s['soru']},'o':{'a':o['ad'],'t':o['adtr'],'p':o['p'],'q':o['soru'],'g':o.get('sozluk',{})},'y':{'g':y['g'],'s':y['sart'],'n':y['en_az'],'o':y['ornek']},'h':{'e':h['e'],'a':h['ad'],'b':h['bilgi']},'ix':ix,**ustL,**({'q':{a:b for a,b in E2['v'].items() if a!='n'}} if E2.get('v') else {}),**({'x':XO} if XO else {}),'gl':CI['gloss'],**({'p':PR} if PR else {})}
    json.dump(R,open(SITE+f'v/c{i}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    SEH.append({'lv':x['lv'],'bl':x['bl'],'ad':x['ad'],'tema':x['tema'],'r':ad,'d':[d['ad'] for d in c['dugum']],'q':[d['soru'] for d in c['dugum']],'mc':M2['adtr'],'kn':len(K),**({'x':[XO['adtr'],XO['motif']['adtr'],XO['motif']['e'],XO['motif']['ad']]} if XO else {})})
DEN=[]
for z in range(1,7):
    f=B+f'icerik/t{z}.json'
    if not os.path.exists(f):
        if not taslak: sys.exit(f'deneme {z} eksik')
        continue
    T=json.load(open(f,encoding='utf8')); ixf=B+f'ses/ixt{z}.json'; T['ix']=json.load(open(ixf)) if os.path.exists(ixf) else {'e':{},'el':[]}
    json.dump(T,open(SITE+f'v/t{z}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); DEN.append([z,T['konu']])
json.dump(OK,open(OP,'w'),ensure_ascii=False)
# defter araması: özet sayfalarının düz metni
def katla(t): return re.sub(r'\s+',' ',re.sub(r'[\[\]“”"]','',t).replace('I','ı').replace('İ','i').lower().replace('ı','i').translate(str.maketrans('âàîû’‘',"aaiu''"))).strip()
DF={}
for x in H:
    i=x['n']-1; R=json.load(open(SITE+f'v/c{i}.json',encoding='utf8'))
    for z in(0,1):
        A=R['g']['ders'][z][-1]; DF[f'{i}.{z}']=katla(' '.join(A[1]+[o[0]+' '+o[1] for o in A[2]]+[q['b']+' '+q['m'] for q in R['d'][z]['c']]))
json.dump(DF,open(SITE+'v/defter.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
shutil.copy(B+'veri_dil.json',SITE+'v/dil.json')
# ozel adlar: cumle icinde hep buyuk harfle gecenler
SOZEL=sorted(w for w,k in mid.items() if low[w.lower()]==0 or w in('May','March','Turkish','English'))
# temel kelimeler sozlugu (islev kelimeleri, zamirler ...)
TEMEL=json.load(open(B+'arac/temel.json'))
for k,v in TEMEL.items(): SOZ.setdefault(k,v)
SOZ.update(json.load(open(B+'arac/sozluk_ek.json',encoding='utf8')))
from lemminflect import getAllInflections
BIC={}
for w in list(SOZ):
    if ' ' in w: continue
    for v in getAllInflections(w).values():
        for f in v:
            if f!=w and f not in SOZ and not re.search(r'(s|ed|ing)$',f): BIC.setdefault(f,w)
json.dump({'k':SOZ,'b':BIC},open(SITE+'v/sozluk.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for a,e in(('kapi','🚪'),('kale','🏰')):
    f,_=emoji_dosya(e); im=Image.open(f).convert('RGBA'); im.thumbnail((132,132)); im.save(SITE+f'h/{a}.webp',quality=82,method=6)
# köy eşyaları ve hikâye arka planları
import re as _r
JS=open(B+'oyun/koy.js',encoding='utf8').read()+open(B+'oyun/macera.js',encoding='utf8').read()+''.join(open(B+'oyun/'+q,encoding='utf8').read() for q in('oda.js','yaris.js','deneme.js') if os.path.exists(B+'oyun/'+q)); EM=set(_r.findall(r"\[\['(.+?)'|\], \['(.+?)', '",JS.split('const esKod')[0])); EM={a or b for a,b in EM}|EMX
import unicodedata
fon=JS[JS.index('const FON'):JS.index('const fonCiz')]
for t in _r.findall(r"'([^'#]+)'\]",fon):
    g='';
    for c in t:
        if c=='\ufe0f': g+=c; EM.add(g); g=''; continue
        if g: EM.add(g)
        g=c
    if g: EM.add(g)
os.makedirs(SITE+'b',exist_ok=True); eksikE=[]
for e in EM:
    f,_=emoji_dosya(e)
    if not f: eksikE.append(e); continue
    kod='-'.join(f'{ord(c):x}' for c in e if c!='\ufe0f'); im=Image.open(f).convert('RGBA'); im.thumbnail((150,150)); im.save(SITE+f'b/{kod}.webp',quality=80,method=6)
print('köy/hikâye simgesi',len(EM),'eksik',eksikE)
for r in '_fire _coin h1 h2 h3 h4 h5 h6 g1 g2'.split(): shutil.copy(f'/home/claude/kb-pages/oyun/i/{r}.webp',SITE+f'i/{r}.webp')
# yazi tipleri (yalniz gereken harfler)
if not os.path.exists(SITE+'f/andika-400.woff2'):
    from fontTools.ttLib import TTFont
    from fontTools.merge import Merger
    N='/home/claude/npm/node_modules/@fontsource/'; U='U+20-7E,U+A0-FF,U+11E,U+11F,U+130,U+131,U+15E,U+15F,U+2013,U+2014,U+2018-201D,U+2022,U+2026'
    for ad,p,w in(('baloo','baloo-2',800),('baloo','baloo-2',600),('andika','andika',400),('andika','andika',700)):
        P=[]
        for s in('latin','latin-ext'):
            q=f'/tmp/{ad}{w}{s}.ttf'; subprocess.run(['pyftsubset',N+f'{p}/files/{p}-{s}-{w}-normal.woff2',f'--unicodes={U}',f'--output-file={q}','--layout-features=kern,liga,mark,ccmp,locl'],check=True); P.append(q)
        m=Merger().merge(P); m.flavor='woff2'; m.save(SITE+f'f/{ad}-{w}.woff2')
# ses paketleri
SESV={}; MB=[0]*6
for z,_ in DEN:
    f=B+f'ses/t{z}.bin'
    if os.path.exists(f):
        b=open(f,'rb').read(); SESV[f't{z}']=hashlib.sha256(b).hexdigest()[:6]; g=SITE+f's/t{z}.bin'
        if not os.path.exists(g) or open(g,'rb').read()!=b: open(g,'wb').write(b)
for i in range(len(SEH)):
    for t in 'kdeq':
        f=B+f'ses/{t}{i}.bin'
        if os.path.exists(f):
            b=open(f,'rb').read(); SESV[t+str(i)]=hashlib.sha256(b).hexdigest()[:6]; g=SITE+f's/{t}{i}.bin'
            if not os.path.exists(g) or open(g,'rb').read()!=b: open(g,'wb').write(b)
            MB[SEH[i]['bl']]+=len(b)/1e6
vh=hashlib.sha256(b''.join(open(f,'rb').read() for f in sorted(glob.glob(SITE+'v/*.json')))+b''.join(open(B+'oyun/'+f,'rb').read() for f in('stil.css','cizim.js','motor.js','oyunlar.js','oyun2.js','dersler.js','doktor.js','macera.js','oda.js','yaris.js','deneme.js','koy.js','ekran.js','index.html'))+json.dumps(SESV).encode()).hexdigest()[:10]
open(SITE+'sehirler.js','w',encoding='utf8').write('/* yap.py yazar */\nconst SURUM="'+vh+'",SEHIR='+json.dumps(SEH,ensure_ascii=False,separators=(',',':'))+',SOZEL='+json.dumps(SOZEL,ensure_ascii=False,separators=(',',':'))+',SESV='+json.dumps(SESV,separators=(',',':'))+',MB='+json.dumps([round(m,1) for m in MB])+',DEN='+json.dumps(DEN,ensure_ascii=False)+';\n')
for f in('stil.css','cizim.js','motor.js','oyunlar.js','oyun2.js','dersler.js','doktor.js','macera.js','oda.js','yaris.js','deneme.js','koy.js','ekran.js'): shutil.copy(B+'oyun/'+f,SITE+f)
open(SITE+'index.html','w',encoding='utf8').write(open(B+'oyun/index.html',encoding='utf8').read().replace('{URL}',URL).replace('{SURUM}',vh))
json.dump({'name':'Bavi ve Dolaşık','short_name':'Dolaşık','description':"Sıfırdan B2'ye İngilizce oyunu",'lang':'tr','id':'./','start_url':'./','scope':'./','display':'standalone','orientation':'portrait','background_color':'#a9dccb','theme_color':'#a9dccb','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png','purpose':'any'},{'src':'icon-512.png','sizes':'512x512','type':'image/png','purpose':'any'},{'src':'icon-maske.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},open(SITE+'manifest.json','w'),ensure_ascii=False,indent=1)
core=['./','index.html','manifest.json','icon-192.png','apple-touch-icon.png']+[f'{f}?{vh}' for f in('stil.css','sehirler.js','cizim.js','motor.js','oyunlar.js','oyun2.js','dersler.js','doktor.js','macera.js','oda.js','yaris.js','deneme.js','koy.js','ekran.js')]+['f/'+f for f in sorted(os.listdir(SITE+'f'))]+['h/'+f for f in sorted(os.listdir(SITE+'h'))]+['i/'+f for f in sorted(os.listdir(SITE+'i'))]+['b/'+f for f in sorted(os.listdir(SITE+'b'))]
open(SITE+'sw.js','w').write('const V="b2-'+vh+'",C='+json.dumps(core)+''';
/* Çevrimdışı dosyası (yap.py yazar). Çekirdek kurulumda iner. Şehir içerikleri (v/) sürümle, sesler (s/) kendi parmak iziyle saklanır;
   ses paketi değişmedikçe yeni sürümde yeniden inmez. Yalnız b2- ile başlayan önbelleklere dokunur. */
const SES="b2-ses",ICR="b2-ic";
self.addEventListener("install",e=>e.waitUntil(caches.open(V).then(c=>Promise.all(C.map(u=>fetch(new Request(u,{cache:"reload"})).then(r=>{if(!r.ok)throw u;return c.put(u,r)})))).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("b2-")&&x!==V&&x!==SES&&x!==ICR).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const eski=(c,u)=>c.keys().then(k=>Promise.all(k.filter(r=>new URL(r.url).pathname===u.pathname&&r.url!==u.href).map(r=>c.delete(r))));
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin)return;
 const m=/\\/(s|v)\\/[^/]+$/.exec(u.pathname);
 if(m)return e.respondWith(caches.open(m[1]==="s"?SES:ICR).then(async c=>{const h=await c.match(u.href);if(h)return h;try{const r=await fetch(e.request);if(r.ok){c.put(u.href,r.clone()).then(()=>eski(c,u)).catch(()=>{})}return r}catch(x){const y=(await c.keys()).find(r=>new URL(r.url).pathname===u.pathname);if(y)return c.match(y);throw x}}));
 if(e.request.mode==="navigate")return e.respondWith(caches.open(V).then(async c=>{try{const r=await Promise.race([fetch(e.request),new Promise((_,x)=>setTimeout(x,3500))]);if(r.ok)return r;throw 0}catch(x){return(await c.match("index.html"))||fetch(e.request)}}));
 e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).catch(()=>caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||Response.error()))))});
''')
print('site hazır',len(SEH),'şehir, sürüm',vh,'ses MB',[round(m,1) for m in MB],'özel ad',len(SOZEL))
