#!/usr/bin/env python3
"""Yazı doktorunun söz dağarı: site/v/dil.json. w bilinen kelimeler (sık olandan seyrek olana), n isim, p çoğul, a sıfat, v fiil, d geçmiş, q üçüncü hâl, y hem isim/sıfat hem fiil."""
import json,re,glob,collections,warnings; warnings.filterwarnings('ignore')
from wordfreq import top_n_list,zipf_frequency as zf
from spylls.hunspell import Dictionary
from lemminflect import getInflection,getAllLemmas
B='/home/claude/b2/'; N='/home/claude/npm/node_modules/'
D=[]
import os,tempfile,shutil
for p in('dictionary-en','dictionary-en-gb'):
    t=tempfile.mkdtemp(); shutil.copy(N+p+'/index.aff',t+'/x.aff'); shutil.copy(N+p+'/index.dic',t+'/x.dic'); D.append(Dictionary.from_files(t+'/x'))
tum=collections.Counter()
def gez(x):
    if isinstance(x,str): tum.update(re.findall(r"(?<![A-Za-z'])[a-z]+(?:'[a-z]+)?(?![A-Za-zçğıöşüÇĞİÖŞÜ])",x.replace('’',"'")))
    elif isinstance(x,list): [gez(y) for y in x]
    elif isinstance(x,dict): [gez(y) for y in x.values()]
# yalnız İngilizce metin alanları
def ing(n):
    c=json.load(open(B+f'icerik/c{n:02d}.json')); b=json.load(open(B+f'icerik/b{n:02d}.json')); g=json.load(open(B+f'icerik/g{n:02d}.json')); m=json.load(open(B+f'icerik/m{n:02d}.json'))
    yield from([k[0],k[4]] for k in c['kelime']); yield from(x[0] for d in c['dugum'] for x in d['madde']); yield from(x[1] for x in c['konusma']['s']); yield from(p[0] for p in c['okuma']['p']); yield c['yazma']['ornek']
    yield from(x[1] for x in b['dinleme']['s']); yield from([x[0],x[3]] for x in b['rol']['s']); yield b['rol'].get('uzun',{}).get('ornek','') if b['rol'].get('uzun') else ''; yield b['uzunyazi']['ornek'] if b.get('uzunyazi') else ''; yield [p[0] for p in b['uzun']['p']] if b.get('uzun') else ''; yield [q[0] for q in b.get('obek',[])]
    yield from(x[0] for L in g['madde'] for x in L); yield [q['t'] for q in g['bosluk']]; yield from(x[1] for x in m['s'] if x[0] not in('fon','ses','?'))
import os
for n in range(1,145):
    if all(os.path.exists(B+f'icerik/{t}{n:02d}.json') for t in 'cbgm'): [gez(x) for x in ing(n)]
    if os.path.exists(B+f'icerik/v{n:02d}.json'): [gez(x[1]) for x in json.load(open(B+f'icerik/v{n:02d}.json'))['panel']['s']]
bil=lambda w:any(d.lookup(w) for d in D)
W=[w for w in top_n_list('en',110000,wordlist='large') if re.fullmatch(r"[a-z]+(?:'[a-z]+)?",w) and len(w)>1 and (tum[w]>1 or bil(w))]
for w in tum:
    if w not in W and len(w)>1: W.append(w)
W=[w for w in W if not w.endswith("'s") or w in("it's","he's","she's","that's","there's","what's","who's","let's","here's","where's","how's","when's")]
W=['a','i']+sorted(dict.fromkeys(W),key=lambda w:-zf(w,'en'))
KEL=[k for n in range(1,145) if __import__('os').path.exists(B+f'icerik/c{n:02d}.json') for k in json.load(open(B+f'icerik/c{n:02d}.json'))['kelime']+json.load(open(B+f'icerik/b{n:02d}.json')).get('obek',[])]
tip=lambda t:{k[0].lower() for k in KEL if k[2]==t and re.fullmatch('[a-z]+',k[0].lower())}
EKN=set('father mother brother sister son daughter husband wife uncle aunt boss doctor teacher dog cat city town house car family job school friend person child man woman student problem idea question country reason animal story word day week month year hour minute movie film character actor actress result experiment sample test book phone computer room door window table chair bag box pen letter picture photo street park garden restaurant hotel shop store market bus train plane bike ship boat ticket trip holiday game song party dinner lunch breakfast meal cake apple egg tree flower bird fish sea river mountain island village building office company project plan meeting report class lesson exam course answer mistake name number place world life head hand eye foot hour leader nurse engineer driver waiter waitress manager lawyer farmer singer artist writer player'.split())
EKA=set('happy sad good bad big small new old young tall short hungry thirsty tired angry hot cold warm cool beautiful ugly nice kind rich poor busy free sick ill healthy strong weak clean dirty easy difficult hard important interesting boring bored exciting excited expensive cheap fast slow long early late ready sure afraid scared funny famous friendly polite quiet loud lazy clever smart intelligent stupid careful careless dangerous safe delicious different similar married single surprised nervous worried proud jealous lonely lucky unhappy crowded empty full heavy light dark bright modern popular comfortable useful useless wonderful terrible great amazing awful perfect necessary possible impossible wrong true false red blue green yellow black white brown pink orange purple gray'.split())
n=tip('i')|EKN; a=tip('s')|EKA; v=tip('f')|set(re.search(r"const V = K\('([^']+)'\)",open(B+'oyun/doktor.js',encoding='utf8').read())[1].split())
SAYMAZ=set('information advice news homework housework furniture equipment luggage baggage knowledge money traffic progress bread water milk tea coffee rice sugar salt meat cheese butter weather music work research evidence help time luck fun health love peace air rain snow electricity software energy pollution violence happiness sadness patience courage freedom literature poetry english turkish physics mathematics math politics economics police people staff clothes trousers jeans glasses scissors data media series species means crossroads headquarters'.split())
bi=lambda w,t:getInflection(w,tag=t)
p={}; d=set(); q=set()
for w in n-SAYMAZ:
    for x in bi(w,'NNS'):
        if x!=w and x not in n and x.endswith(('s','n','e','i','a')): p[x]=w
for w in v:
    d|=set(bi(w,'VBD')); q|=set(bi(w,'VBN'))
q|=set('burnt learnt spelt spoilt dreamt leant leapt smelt spilt built made done gone seen'.split())
L0=lambda w,t:t in getAllLemmas(w) and any(getAllLemmas(w)[t])
y={w for w in n|a if L0(w,'VERB')}|{w for w in v if L0(w,'ADJ')}
json.dump({'w':' '.join(w+('*' if L0(w,'VERB') or L0(w,'AUX') or "'" in w else '') for w in W),'n':' '.join(sorted(n-SAYMAZ)),'u':' '.join(sorted(SAYMAZ)),'p':' '.join(sorted(p)),'a':' '.join(sorted(a)),'v':' '.join(sorted(v)),'d':' '.join(sorted(d)),'q':' '.join(sorted(q)),'y':' '.join(sorted(y))},open(B+'veri_dil.json','w'),ensure_ascii=False,separators=(',',':'))
print('bilinen',len(W),'isim',len(n),'çoğul',len(p),'sıfat',len(a),'fiil',len(v),'KB',os.path.getsize(B+'veri_dil.json')//1024)
