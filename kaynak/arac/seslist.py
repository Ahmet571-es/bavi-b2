"""Ses listesini çıkarır: uretim/liste.jsonl (benzersiz klipler) ve ses/sira{i}.json (şehir başına klip sırası). Fonemler burada, okunuş düzeltmeleriyle üretilir."""
import json,re,hashlib,sys,os
B='/home/claude/b2/'; sys.path.insert(0,B+'arac')
from mufredat import hepsi
from fonem import kfonem as fonem
H=hepsi(); os.makedirs(B+'ses',exist_ok=True)
HZ={'A1':.86,'A2':.91,'B1':.96,'B2':1.0}
KL={}; SY={}
def ek(t,v,h,w=0,tip=''):
    t=t.replace('[','').replace(']','').replace('’',"'").replace('“','"').replace('”','"').strip(); f=fonem(t,tip,w,'en-gb' if v[0]=='b' else 'en-us')
    i=hashlib.sha1(f'{f}|{v}|{h}'.encode()).hexdigest()[:14]; KL[i]={'id':i,'t':t,'v':v,'h':h,'f':f,'w':w}; return i
sec=[int(a) for a in sys.argv[1:]] or range(1,85)
for n in sec:
    x=H[n-1]; c=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8')); h=HZ[x['lv']]; U=['af_heart','am_michael','af_bella','am_fenrir']; ing=x['lv'] in('B1','B2') and n%3==0
    k=[ek(q[0],'af_heart',.88,1,q[2]) for q in c['kelime']]+[ek(q[4],U[j%4],h) for j,q in enumerate(c['kelime'])]
    d=[]
    for z,q in enumerate(c['dugum']):
        d+=[ek(o[0],'af_heart',h) for e in q['kart'] for o in e['o']]; d+=[ek(m[0],U[(j+z)%2],h) for j,m in enumerate(q['madde'])]; d+=[ek(b,'af_heart',h) for a,b,_ in q['don']]
    s=c['konusma']; ks=('bf_emma','bm_george') if ing else (['af_heart','af_bella'][n%2],['am_michael','am_fenrir'][n//2%2])
    d+=[ek(l[1],ks[0] if s['kim'][l[0]][1]=='k' else ks[1],h+.02) for l in s['s']]
    ov=('bm_george' if n%2 else 'bf_emma') if ing else U[n%4]; d+=[ek(p[0],ov,h) for p in c['okuma']['p']]
    json.dump({'k':k,'d':d},open(B+f'ses/sira{n-1}.json','w')); SY[n]=len(k)+len(d)
var=set(); 
if os.path.isdir(B+'ses/mp3'): var={f[:-4] for f in os.listdir(B+'ses/mp3')}
Y=[v for i,v in KL.items() if i not in var]; Y.sort(key=lambda c:len(c['f']))
with open(B+'uretim/liste.jsonl','w',encoding='utf8') as f:
    for v in Y: f.write(json.dumps(v,ensure_ascii=False)+'\n')
with open(B+'uretim/tum.jsonl','w',encoding='utf8') as f:
    for v in KL.values(): f.write(json.dumps(v,ensure_ascii=False)+'\n')
print('klip',len(KL),'yeni',len(Y),'harf',sum(len(v['t']) for v in Y))
