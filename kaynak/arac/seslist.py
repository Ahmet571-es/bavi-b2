"""Ses listesini çıkarır: uretim/liste.jsonl (benzersiz klipler) ve ses/sira{i}.json (şehir başına klip sırası). Fonemler burada, okunuş düzeltmeleriyle üretilir."""
import json,re,hashlib,sys,os
B='/home/claude/b2/'; sys.path.insert(0,B+'arac')
from mufredat import hepsi
from fonem import kfonem as fonem
H=hepsi(); os.makedirs(B+'ses',exist_ok=True)
HZ={'A1':.86,'A2':.91,'B1':.96,'B2':1.0}
KL={}; SY={}
MV={'anlat':'af_heart','bavi':'am_puck','tangle':'am_onyx','fuzz':'bm_fable','mina':'af_nova','kemal':'bm_george','snip':'bf_isabella','pip':'am_eric','sen':'af_river','linnet':'bf_isabella','flatt':'bm_daniel','crumb':'af_sky'}; YV={'k':['af_bella','af_sarah','bf_emma'],'e':['am_michael','am_fenrir','bm_daniel']}
# kalabalık sohbet: aynı konuşmada sesler birbirinden ayrılsın; Amerikan ve İngiliz sesleri karışık
MASA={'k':['af_bella','bf_emma','af_sarah','af_kore','bf_isabella'],'e':['am_michael','bm_george','am_fenrir','bm_daniel','am_puck']}
def masa(kim,k):
    s={'k':k,'e':k+1}; r=[]
    for _,g,*_ in kim: r.append(MASA[g][s[g]%5]); s[g]+=1
    return r
yuk=lambda t,n: json.load(open(B+f'icerik/{t}{n:02d}.json',encoding='utf8')) if os.path.exists(B+f'icerik/{t}{n:02d}.json') else None
kb=lambda t:' '.join(t.split())
def ek(t,v,h,w=0,tip=''):
    t=t.replace('[','').replace(']','').replace('’',"'").replace('“','"').replace('”','"').strip(); f=fonem(t,tip,w,'en-gb' if v[0]=='b' else 'en-us')
    i=hashlib.sha1(f'{f}|{v}|{h}'.encode()).hexdigest()[:14]; KL[i]={'id':i,'t':t,'v':v,'h':h,'f':f,'w':w}; return i
sec=[int(a) for a in sys.argv[1:]] or range(1,145)
for n in sec:
    x=H[n-1]; c=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8')); h=HZ[x['lv']]; hd=h+(.04 if x['bl']==4 else .08 if x['bl']==5 else 0); U=['af_heart','am_michael','af_bella','am_fenrir']; ing=x['lv'] in('B1','B2') and n%3==0
    k=[ek(q[0],'af_heart',.88,1,q[2]) for q in c['kelime']]+[ek(q[4],U[j%4],h) for j,q in enumerate(c['kelime'])]
    d=[]
    for z,q in enumerate(c['dugum']):
        d+=[ek(o[0],'af_heart',h) for e in q['kart'] for o in e['o']]; d+=[ek(m[0],U[(j+z)%2],h) for j,m in enumerate(q['madde'])]; d+=[ek(b,'af_heart',h) for a,b,*_ in q['don']]
    s=c['konusma']; ks=('bf_emma','bm_george') if ing else (['af_heart','af_bella'][n%2],['am_michael','am_fenrir'][n//2%2])
    d+=[ek(l[1],ks[0] if s['kim'][l[0]][1]=='k' else ks[1],h+.02) for l in s['s']]
    ov=('bm_george' if n%2 else 'bf_emma') if ing else U[n%4]; d+=[ek(p[0],ov,h) for p in c['okuma']['p']]
    e={}; G,M,Q=yuk('g',n),yuk('m',n),yuk('b',n)
    if G:
        for z in (0,1):
            for j,A in enumerate(G['ders'][z]):
                O=[o[0] for o in (A[2] if len(A)>2 else [])] if A[0] in('anlat','kesfet','ozet') else [A[1]] if A[0]=='sor' else [A[2][0][0]] if A[0]=='durum' else [A[4]] if A[0]=='dolasik' else [A[2]] if A[0]=='kur' else []
                for v,t in enumerate(O): e[f'g{z}.{j}.{v}']=ek(t,U[(j+v)%2],h)
            for j,m in enumerate(G['madde'][z]): e[f'm{z}.{16+j}']=ek(m[0],U[(j+z)%4],h)
            for j,x2 in enumerate(G['don'][z]): e[f't{z}.{3+j}']=ek(x2[1],'af_heart',h)
            b=G['bosluk'][z]; t=re.sub(r'\{(\d)\}',lambda q:b['b'][int(q[1])-1][0],b['t']); t=re.sub(r'(^|[.!?]["”]?\s+)([a-z])',lambda q:q[1]+q[2].upper(),t); e[f'z{z}']=ek(kb(t),U[(n+z)%4],h)
    if M:
        yn={a:YV[g][(n+i)%3] for i,(a,g,*_) in enumerate(M['yeni'])}; vs=lambda a:MV.get(a) or yn[a]
        for j,q in enumerate(M['s']):
            if q[0] in('fon','ses'): continue
            if q[0]=='?':
                for v,a in enumerate(q[2]): e[f'v{j}.{v}']=ek(a[0],MV['sen'],h+.02) if v==0 else ek(a[3],vs(a[2]),h+.04)
            else: e[f'v{j}']=ek(q[1],vs(q[0]),h+(.02 if q[0]=='anlat' else .05))
    if Q:
        D2=Q['dinleme']; kv=[YV[g][(n+i)%3] for i,(_,g) in enumerate(D2['kim'])]
        for j,l in enumerate(D2['s']): e[f'n{j}']=ek(l[1],kv[l[0]],hd+.02)
        R2=Q['rol']; rv=YV[R2['kim'][1]][n%3]
        for j,l in enumerate(R2['s']): e[f'rn{j}']=ek(l[0],rv,hd+.02); e[f'rb{j}']=ek(l[3],'af_heart' if n%2 else 'am_michael',h)
        if 'uzun' in R2: e['ru0']=ek(kb(R2['uzun']['ornek']),'am_michael' if n%2 else 'af_heart',h)
        for j,p2 in enumerate(Q.get('uzun',{}).get('p',[])): e[f'u{j}']=ek(kb(p2[0]),['af_bella','am_michael','bf_emma','am_fenrir','af_sarah','bm_daniel'][n%6],h)
        for j,q in enumerate(Q.get('obek',[])): e[f'w{40+j}']=ek(q[0],'af_heart',.88,1,q[2]); e[f'c{40+j}']=ek(q[4],U[j%4],h)
    P=yuk('p',n)
    if P:
        for a in('acik','turet'):
            q=P[a]; ck=(lambda i:q['b'][i][0]) if a=='acik' else (lambda i:q['b'][i][1]); t=re.sub(r'\{(\d)\}',lambda z:ck(int(z[1])-1),q['t'])
            for j,pr in enumerate([z for z in re.split(r'\n+',t) if z.strip()]): e[f'p{a[0]}{j}']=ek(kb(pr),['am_michael','af_heart'][(n+(a=='acik'))%2],h)
        for j,q in enumerate(P['es']): e[f'pe{j}']=ek(kb(q['b'].replace('____',q['c'][0])),U[j%4],h)
        if 'secme' in P: q=P['secme']; e['ps']=ek(kb(re.sub(r'\{(\d)\}',lambda z:q['b'][int(z[1])-1][0],q['t'])),['af_bella','am_michael'][n%2],h)
    qq={}; V=yuk('v',n); X=yuk('x',n)
    if V:
        kv=masa(V['panel']['kim'],n)
        for j,l in enumerate(V['panel']['s']): qq[f'q{j}']=ek(kb(l[1]),kv[l[0]],round(hd+.03+(l[0]%3)*.02,2))
    if X:
        vs=lambda a:MV.get(a) or {'k':'af_bella','e':'am_michael'}[a]
        for ad in('giris','cikis'):
            for j,q in enumerate(X[ad]): qq[f'x{ad[0]}{j}']=ek(q[1],vs(q[0]),h+(.02 if q[0]=='anlat' else .05))
        for q in X['esya']:
            if q['tip']=='ses': qq['xs_'+q['id']]=ek(kb(q['m']),vs(q['kim']),h+.02)
        if X['kilit'][-1]['tur']=='cumle': qq['xk']=ek(X['kilit'][-1]['c'],MV['sen'],h)
    json.dump({'k':k,'d':d,'e':e,**({'q':qq} if qq else {})},open(B+f'ses/sira{n-1}.json','w')); SY[n]=len(k)+len(d)+len(e)+len(qq)
# deneme sınavları
for z in range(1,7):
    if sys.argv[1:] or not os.path.exists(B+f'icerik/t{z}.json'): continue
    T=json.load(open(B+f'icerik/t{z}.json',encoding='utf8')); e={}; h=1.02
    for i,q in enumerate(T['d1']):
        s={'k':z+i,'e':z+i+1}
        for j,(g,m) in enumerate(q['s']): e[f'a{i}.{j}']=ek(kb(m),MASA[g][s[g]%5],h)
    for j,m in enumerate(T['d2']['s']): e[f'b{j}']=ek(kb(m),{'k':['bf_emma','af_bella'],'e':['bm_george','am_michael']}[T['d2']['kim']][z%2],h)
    kv=masa([(0,g) for g,_ in T['d3']['s']],z)
    for i,(g,L) in enumerate(T['d3']['s']):
        for j,m in enumerate(L): e[f'c{i}.{j}']=ek(kb(m),kv[i],h+.02)
    kv=masa(T['d4']['kim'],z+2)
    for j,(i,m) in enumerate(T['d4']['s']): e[f'd{j}']=ek(kb(m),kv[i],h+.02)
    json.dump({'e':e},open(B+f'ses/sirat{z}.json','w'))
var=set(); 
if os.path.isdir(B+'ses/mp3'): var={f[:-4] for f in os.listdir(B+'ses/mp3')}
Y=[v for i,v in KL.items() if i not in var]; Y.sort(key=lambda c:len(c['f']))
with open(B+'uretim/liste.jsonl','w',encoding='utf8') as f:
    for v in Y: f.write(json.dumps(v,ensure_ascii=False)+'\n')
with open(B+'uretim/tum.jsonl','w',encoding='utf8') as f:
    for v in KL.values(): f.write(json.dumps(v,ensure_ascii=False)+'\n')
print('klip',len(KL),'yeni',len(Y),'harf',sum(len(v['t']) for v in Y))
