import sys,json,re,csv,functools
sys.path.insert(0,'/home/claude/b2/arac')
from mufredat import hepsi
from lemminflect import getAllLemmas, getAllInflections
B='/home/claude/b2/'
H=hepsi(); W=json.load(open(B+'dagitim/sehirler.json'))
LV={}
for r in csv.DictReader(open('/home/claude/work/cefrj-vocabulary-profile-1.5.csv')):
    h=r['headword'].split('/')[0].strip().lower(); l={'A1':1,'A2':2,'B1':3,'B2':4}[r['CEFR']]; LV[h]=min(LV.get(h,9),l)
FUNC=set("""i you he she it we they a an the be am is are was were been being of to in on at by for from with my your his her our their its me him us them this that these those do does did done doing have has had having not no yes and or but if as so than off out up down what which who whom whose when where why how can could will would shall should may might must mine yours hers ours theirs myself yourself himself herself itself ourselves yourselves themselves
n't 's 're 've 'll 'd 'm s t re ve ll d m let o'clock oh mr mrs ms hi hey ok okay english turkish turkey türkiye zero one two three four five six seven eight nine ten there here more most less least better best worse worst first second third fourth fifth sixth seventh eighth ninth tenth nor isn don doesn didn wasn weren aren won couldn wouldn shouldn hasn haven hadn mustn needn cannot gonna""".split())
@functools.lru_cache(None)
def lem(w):
    s={w}
    for l in getAllLemmas(w).values(): s|=set(l)
    if w.endswith("ly"): s|={w[:-2],w[:-2]+'e',w[:-3]+'y',w[:-1]+'e'}
    if w.endswith("er"): s|={w[:-2],w[:-1]}
    if w.endswith("est"): s|={w[:-3],w[:-2]}
    if re.search(r'(.)\1(er|est)$',w): s.add(re.sub(r'(.)(er|est)$','',w))
    if w.endswith('ier') : s.add(w[:-3]+'y')
    if w.endswith('iest'): s.add(w[:-4]+'y')
    return s
SMAX={'A1':(9,8),'A2':(11,11),'B1':(13,13),'B2':(16,18)}
OK={'A1':(45,70),'A2':(90,120),'B1':(150,190),'B2':(220,280)}
KS={'A1':(8,9),'A2':(10,10),'B1':(11,11),'B2':(12,12)}
EA={'A1':15,'A2':25,'B1':45,'B2':70}
def toks(s): return re.findall(r"[A-Za-zÀ-ÿçğıöşüÇĞİÖŞÜ]+(?:-[A-Za-z]+)*",s.replace('[','').replace(']','').replace('’',"'"))
def wc(s): return len(s.replace('[','').replace(']','').split())
BAD=re.compile(r'\b(beer|wine|alcohol|vodka|pork|bacon|casino|sexy?|gun|cigarette|christmas|church)\b',re.I)
def denetle(n,yaz=True):
    E=[];U=[]
    e=lambda *a:E.append(' '.join(map(str,a))); u=lambda *a:U.append(' '.join(map(str,a)))
    x=H[n-1]; lv=x['lv']; L={'A1':1,'A2':2,'B1':3,'B2':4}[lv]
    try: c=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8'))
    except Exception as ex: print(f'şehir {n}: dosya okunamadı: {ex}'); return 1
    known=set(FUNC)
    for i in range(1,n+1):
        for w in W.get(str(i),[]):
            known|={p.lower() for p in re.split(r'[\s-]',w)}|{w.lower()}
    names=set()
    for nm,_ in c['konusma']['kim']: names|={p.lower() for p in nm.split()}
    names|={p.lower() for y in H for p in toks(y['en'])}|{'bavi'}
    gloss={}; 
    for k,v in c['okuma'].get('sozluk',{}).items():
        for p in re.split(r'[\s-]',k.lower()): gloss[p]=v
        gloss[k.lower()]=v
    unk={}
    def scan(s,where,g=False):
        for t in toks(s):
            tl=t.lower()
            if any(ch in tl for ch in 'çğışöü'): continue
            fam=lem(tl)|{p for q in tl.split('-') for p in lem(q)} if '-' in tl else lem(tl)
            if '-' in tl and all(lem(q)&known for q in tl.split('-')): continue
            if fam&known or tl in names: continue
            if g and (tl in gloss or fam&set(gloss)): continue
            if t[0].isupper() and s.find(t)>0 and not s[:s.find(t)].rstrip().endswith(('.','?','!',':','[')): names.add(tl); continue
            unk.setdefault(tl,set()).add(where)
    def eng(s,w):
        if re.search(r'[&%$€£#*_=+<>@]|\d',s): u(w,'simge/rakam:',s)
        if '"' in s or '“' in s: u(w,'tırnak:',s)
        if BAD.search(s): e(w,'uygunsuz kelime:',s)
        if re.search(r'[çğışöüÇĞİŞÖÜ]',s): u(w,'İngilizcede Türkçe harf:',s)
        if s!=s.strip() or '  ' in s: e(w,'boşluk hatası:',s)
    def tr(s,w):
        if not s or s!=s.strip(): e(w,'Türkçesi boş/boşluklu')
    # kelime
    K=c.get('kelime',[])
    if len(K)!=40: e('kelime sayısı',len(K))
    if [k[0] for k in K]!=W[str(n)]:
        for a,b in zip([k[0] for k in K],W[str(n)]):
            if a!=b: e('kelime sırası/adı farklı:',a,'≠',b); break
    trs={}
    for k in K:
        w=k[0]
        if len(k)!=7: e(w,'alan sayısı',len(k)); continue
        if k[1].lower() in trs: e('aynı Türkçe anlam:',w,'/',trs[k[1].lower()],k[1])
        trs[k[1].lower()]=w
        if k[2] not in 'fiszbk' or len(k[2])!=1: e(w,'tür?',k[2])
        if len(k[3])>8: e(w,'emoji?',k[3])
        m=re.findall(r'\[([^\]]+)\]',k[4])
        if len(m)!=1: e(w,'köşeli parantez sayısı',k[4]); continue
        tg=m[0].lower()
        a=set().union(*[lem(p) for p in re.split(r'[\s-]',tg)])|{tg}; b=set(re.split(r'[\s-]',w.lower()))|{w.lower()}
        if not a&b and not set().union(*[lem(p) for p in b])&a: u(w,'hedef kelimeyle uyuşmuyor:',tg)
        if wc(k[4])>SMAX[lv][0]: u(w,'uzun cümle',wc(k[4]),k[4])
        if len(k[6])!=3 or len({q.lower() for q in k[6]})!=3 or tg in [q.lower() for q in k[6]]: e(w,'yanlış seçenekler',k[6])
        if k[4][-1] not in '.?!': e(w,'cümle noktasız',k[4])
        eng(k[4],w); tr(k[5],w); scan(k[4],'kelime:'+w)
        for q in k[6]: scan(q,'seçenek:'+w)
    if len({k[4].lower() for k in K})!=len(K): e('aynı cümle iki kez (kelime)')
    # dugum
    D=c.get('dugum',[])
    if len(D)!=2: e('düğüm sayısı',len(D))
    allm=set()
    for di,d in enumerate(D):
        g=f'düğüm{di+1}'
        if len(d['soru'])>40: u(g,'başlık sorusu uzun',len(d['soru']))
        if len(d['kart'])!=3: e(g,'kart sayısı',len(d['kart']))
        for i,k in enumerate(d['kart']):
            if len(k['m'])>240: u(g,'kart uzun',len(k['m']))
            if not 1<=len(k['o'])<=4: e(g,'kart örnek sayısı')
            for a,b in k['o']: eng(a,g+' kart'); tr(b,g); scan(a,g+' kart')
        if 'y' not in d['kart'][-1]: e(g,'son kartta y (yanlış örnek) yok')
        if len(d['madde'])!=16: e(g,'madde sayısı',len(d['madde']))
        for m in d['madde']:
            if len(m) not in(4,5): e(g,'madde alan sayısı',m[0]); continue
            t=re.findall(r'\[([^\]]+)\]',m[0])
            if len(t)!=1: e(g,'köşeli parantez',m[0]); continue
            if m[0].lower() in allm: e(g,'aynı madde',m[0])
            allm.add(m[0].lower())
            if len(m[2])!=3 or len({q.lower().strip() for q in m[2]})!=3 or t[0].lower() in [q.lower().strip() for q in m[2]]: e(g,'seçenekler',m[0],m[2])
            if wc(m[0])>SMAX[lv][1]: u(g,'uzun',wc(m[0]),m[0])
            if len(m[3])>125: u(g,'neden uzun',len(m[3]),m[0])
            if m[0][-1] not in '.?!': e(g,'noktasız',m[0])
            eng(m[0],g); tr(m[1],g); scan(m[0],g)
            if len(m)==5:
                nz=lambda s:sorted(re.findall(r"[\w'’-]+",s.replace('[','').replace(']','').lower()))
                for al in m[4]:
                    if nz(al)!=nz(m[0]): e(g,'alternatif aynı kelimelerden değil',m[0],'|',al)
        if len(d['don'])!=3: e(g,'dönüştürme sayısı',len(d['don']))
        for a,b,i,*z in d['don']:
            eng(a,g+' don'); eng(b,g+' don'); scan(a,g+' don'); scan(b,g+' don'); tr(i,g)
            if z and (n<85 or len(z)>1 or not isinstance(z[0],list) or any(not isinstance(q,str) or q==b for q in z[0])): e(g,'don 4. alan başka doğru cevaplar listesi olmalı')
    # konusma
    k=c['konusma']; s=k['s']
    if not KS[lv][0]-1<=len(s)<=KS[lv][1]+2: e('konuşma satır sayısı',len(s))
    if sorted(q[1] for q in k['kim'])!=['e','k']: e('konuşmada bir kadın (k) bir erkek (e) olmalı')
    for i,(w,a,b) in enumerate(s): eng(a,f'konuşma{i}'); tr(b,'konuşma'); scan(a,f'konuşma{i}',True)
    if len(k['rol'])!=3 or len({s[i][0] for i,_ in k['rol']})!=1 or any(i==0 for i,_ in k['rol']): e('rol: 3 satır, aynı konuşmacı, 0 olamaz')
    for i,w in k['rol']:
        if len(w)!=2: e('rol yanlış sayısı')
        for q in w: eng(q,'rol'); scan(q,'rol',True)
    if len(k['soru'])!=4: e('konuşma soru sayısı')
    for q in k['soru']:
        if len(q)!=3 or len(q[1])!=3 or len(set(q[1]))!=3: e('konuşma sorusu',q[0])
    # okuma
    o=c['okuma']; tot=sum(wc(p[0]) for p in o['p'])
    if not OK[lv][0]*.9<=tot<=OK[lv][1]*1.12: e('okuma uzunluğu',tot,OK[lv])
    for a,b in o['p']: tr(b,'okuma'); scan(a,'okuma',True); 
    if len(o['soru'])!=5: e('okuma soru sayısı',len(o['soru']))
    lon=0
    for q in o['soru']:
        if len(q)!=3 or len(q[1])!=4 or len(set(q[1]))!=4: e('okuma sorusu',q[0]); continue
        if len(q[1][0])>1.25*max(map(len,q[1][1:])): lon+=1
    if lon>=3: u('okuma: doğru şık çoğu soruda en uzunu',lon)
    y=c['yazma']
    if len(y['sart'])!=3: e('yazma şart sayısı')
    for q in y['sart']:
        if q.lower() not in y['ornek'].lower(): e('yazma örneğinde yok:',q)
    if y['en_az']!=EA[lv]: e('en_az',y['en_az'],'olmalı',EA[lv])
    if wc(y['ornek'])<y['en_az']: e('örnek kısa',wc(y['ornek']))
    scan(y['ornek'],'yazma',True); eng(y['ornek'],'yazma')
    if not c['hatira']['e'] or not c['hatira']['bilgi']: e('hatıra')
    hard={w:p for w,p in unk.items() if min([LV.get(q,5) for q in lem(w)])>L}
    easy={w:p for w,p in unk.items() if w not in hard}
    lim={1:6,2:16,3:26,4:36}[L]
    if hard: u('SEVİYENİN ÜSTÜNDE, öğretilmemiş (değiştir; okuma/konuşmadaysa sozluk):',', '.join(f"{w}<{sorted(p)[0]}>" for w,p in sorted(hard.items())))
    if easy: (u if len(easy)<=lim else e)(f'öğretilmemiş ama seviyeye uygun ({len(easy)}, sınır {lim}):',', '.join(f"{w}<{sorted(p)[0]}>" for w,p in sorted(easy.items())))
    if yaz:
        print(f"--- şehir {n} {x['ad']} [{lv}] HATA {len(E)} UYARI {len(U)} (okuma {tot} kelime)")
        for q in E: print('  HATA',q)
        for q in U: print('  UYARI',q)
    return len(E)
if __name__=='__main__':
    a=[int(v) for v in sys.argv[1:]] or range(1,145)
    t=sum(denetle(n) for n in a); print('TOPLAM HATA',t)
