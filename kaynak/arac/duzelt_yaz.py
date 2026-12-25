"""Eş yazımlı kelimelerin her geçişine olması gereken okunuşu kurallarla verir; ses motorununkinden farklıysa duzelt.json'a yazar. Elle kararlar ELLE'de."""
import json,re,sys; sys.path.insert(0,'/home/claude/b2/arac')
import fonem as F
ELLE=json.load(open('/home/claude/b2/arac/elle.json')) if __import__('os').path.exists('/home/claude/b2/arac/elle.json') else {}
L={}
for l in open('/home/claude/b2/uretim/tum.jsonl',encoding='utf8'):
    c=json.loads(l)
    if not c['w']: L[c['t']]=c
NB=r"(?:a|an|the|this|that|my|your|his|her|its|our|their|no|any|some|every|each|new|old|big|first|last|good|bad|great|of|in|for|with|full|special|more|many|two|three|whole|own|same|public|local|heavy|careful|clear|sharp|sudden|steady|slight|small|large|huge|strange|birthday|current|world|school|science|group|environmental|conservation|online|game|singing|video|social|quiet|peaceful|year|home|email)"
TEK=[('live','live? then she','live.s'),('live','unfold live on','live.s'),('read','are read by','read.g'),('read','simply read the word','read.g'),('read','had her read it','read.f'),('use','make use of','use.i'),('lives','working lives','lives.i')]+[('read', 'but then a child read it', 'read.g'), ('read', 'i read your message too', 'read.g'), ('read', 'my grandfather read the whole', 'read.g'), ('read', 'too! i read it to the whole', 'read.g'), ('read', 'nobody ever read.', 'read.g'), ('read', 'one essay and read it to', 'read.g'), ('read', 'we read the arguments', 'read.g'), ('read', 'the book that i read was', 'read.g'), ('read', 'gray machines, read long', 'read.g'), ('read', 'then i read that the falling', 'read.g'), ('read', 'top, a card. i read it', 'read.g'), ('read', 'sat down and read to me', 'read.g'), ('read', 'lana read the', 'read.g'), ('read', 'morning, read the front page', 'read.g'), ('read', 'the paper and read, "storm', 'read.g'), ('read', 'people read my labels', 'read.g'), ('read', "the way they read other people's mail", 'read.g'), ('read', 'he only read the forecast', 'read.g'), ('read', 'marsh, i read your', 'read.g'), ('read', 'defne read it twice', 'read.g'), ('read', 'i read all this', 'read.g'), ('read', "i'd read that page", 'read.g'), ('read', "i'd read everything", 'read.g'), ('read', 'jonas read the line', 'read.g'), ('read', 'to the inn and read it', 'read.g'), ('read', 'then i read your answer', 'read.g'), ('read', 'on the floor and read the', 'read.g'), ('read', 'was. i read thirty', 'read.g'), ('read', 'at the door read it through', 'read.g'), ('read', "i'd read the book, so", 'read.g'), ('read', 'maes read it three', 'read.g'), ('read', 'then i read it again, and', 'read.g'), ('read', 'way down that i read the', 'read.g'), ('read', 'grandma read it twice', 'read.g'), ('read', 'my uncle read the sign', 'read.g'), ('read', 'so when i read that people', 'read.g'), ('read', 'bedroom, and i read for all', 'read.g'), ('read', 'below the shelf and read as', 'read.g'), ('read', 'my back and read the paper', 'read.g'), ('read', 'other one read it, went', 'read.g'), ('read', 'has anybody read this thing', 'read.g'), ('read', 'i had to read your lips', 'read.f'), ('live', 'lines, live from', 'live.s'), ('live', 'lines," live from', 'live.s'), ('live', 'live coverage', 'live.s'), ('live', 'live cameras', 'live.s'), ('live', 'announced live on', 'live.s'), ('live', 'live radio', 'live.s'), ('live', 'us, live on air', 'live.s'), ('live', "we're live from", 'live.s'), ('live', 'we were live.', 'live.s'), ('live', 'live event', 'live.s'), ('live', 'street, live from', 'live.s'), ('live', 'are we still live?', 'live.s'), ('close', 'close call', 'close.s'), ('close', 'close encounter', 'close.s'), ('close', 'swan up close', 'close.s'), ('close', 'seen up close', 'close.s'), ('close', "it's close. in", 'close.s'), ('close', 'had to be close. but', 'close.s'), ('close', 'dark and close,', 'close.s'), ('close', 'close-knit', 'close.s'), ('close', 'did was close the', 'close.f'), ('bow', 'in a bow tie', 'bow.i'), ('bow', 'at your bow. if', 'bow.i'), ('object', 'neighbors object to', 'object.f'), ('objects', 'roommate objects to', 'objects.f'), ('records', 'lena records homes', 'records.f'), ('tear', 'the tear closes', 'tear.f'), ('suspect', 'does he suspect that', 'suspect.f'), ('suspect', 'did the king suspect', 'suspect.f'), ('use', 'before use.', 'use.i'), ('use', 'use unknown', 'use.i'), ('use', 'widespread use', 'use.i'), ('use', 'made use of', 'use.i')]
def karar(w,o,s,t):
    """w kelime, o önceki metin, s sonraki metin"""
    cev=(o[-40:]+w+s[:40]).lower()
    for a,b,c in TEK:
        if a==w and b in cev and b.index(w)>=0 and (o[-40:].lower()+w).endswith(b[:b.index(w)]+w): return c
    o=o.lower().rstrip(); s=s.lower().lstrip(' '); b=re.search(r"([a-z']+)[,]?$",o); b=b[1] if b else ''; a=re.match(r"[ ]*([a-z']+)",s); a=a[1] if a else ''
    ad=bool(re.fullmatch(NB,b)); to=b=='to'; mod=b in("to can could will would shall should may might must don't doesn't didn't can't won't couldn't wouldn't shouldn't not i we you they and please let's never always often usually ever cannot mustn't".split())
    if w=='live':
        if b=='a' or (b=='be' and a=='') or (b in('report','reports','reporting','reported') and a=='from'): return 'live.s'
        if b in('play','plays','played','concert','sing','sings','broadcast','perform','music','show','it','watch') and a in('','here','on','in','every','at') and b!='it': return 'live.s'
        if a in('music','jazz','concert','concerts','show','shows','broadcast','transmission','performance','stream','band','television','tv','report'): return 'live.s'
        return 'live.f'
    if w=='lives': return 'lives.i' if (ad or b in('our','their','save','saves','saved','saving','change','changed','changes','human','people','daily','thousands','easier','lose','lost')) and b not in('that',) else 'lives.f'
    if w=='living': return 'living.f'
    if w=='close':
        if a in('to','together','friend','friends','relationship','family','enough','by','look','eye','behind') and not (b in('to','will','would','bound') and a!='to'): 
            if a=='to' or b not in('to','will'): return 'close.s'
        if b in('too','so','very','how','quite','stand','stay','get','really','pretty','as','been','come','came','sit','sat','surprisingly','is','are','was','were') : return 'close.s'
        return 'close.f'
    if w in('closer','closest'): return w+'.s'
    if w=='closed': return 'closed.f'
    if w=='closes': return 'closes.f'
    if w=='use' and a=='to' and re.search(r'\b(did|didn\'t)\b',o): return 'use.i'
    if w=='use': return 'use.i' if (b in('the','of','no','in','any','its','commercial','some','daily','much','great','personal','good','a','energy','water','their','it\'s','further') and not (b in('it',) )) and a not in('it','them','this','these') else 'use.f'
    if w=='uses': return 'uses.i' if ad or b in('many','different','several','other') else 'uses.f'
    if w=='excuse': return 'excuse.f' if a in('me','my','us','him','her','the') else 'excuse.i'
    if w in('record','present','object','subject','project','conduct','contract','contrast','conflict','permit','progress','protest','rebel','refund','transfer','transport','upgrade','update','insult','extract','suspect','decrease','increase','import','export','discount','impact','address','decline','attribute','estimate','graduate','research'):
        fiil=mod and not ad
        if b in('to','from') and a in('','.') : fiil=b=='to'
        k=w+('.f' if fiil else '.i'); 
        return k if k in F.A else None
    if w in('records','presents','projects','objects','estimates','graduates','contracts','excuses','houses'):
        k=w+('.i' if ad or b not in('he','she','it','who','which') else '.f'); return k if k in F.A else None
    if w=='wind': return 'wind.f' if a in('down','up') else 'wind.i'
    if w=='bow': return 'bow.f'
    if w=='tear': return 'tear.i' if ad and b!='to' else 'tear.f'
    if w=='perfect': return 'perfect.s'
    if w=='content': return 'content.i'
    if w=='minute': return 'minute.i'
    if w=='separate': return 'separate.f' if mod or a in('the','your','them') else 'separate.s'
    if w=='house': return 'house.i'
    if w=='reads': return None
    if w=='read':
        if re.search(r"\b(have|has|had|'ve|'s|haven't|hasn't|hadn't|been|was|were)( (just|already|ever|never|also|only|not))?( you| she| he| they| i| we)?$",o) and not re.search(r'\b(did|do) was$',o): return 'read.g'
        if b in('be','being','having') or re.search(r"\bhad \w+( not)?$",o): return 'read.g'
        if re.search(r"\b(is|do is|did was)$",o): return 'read.f'
        if re.search(r"\b(did|do|does|can|could|will|would|should|didn't|don't)( \w+){0,2}$",o) and b not in('and','that'): return 'read.f'
        if mod and b not in('i','you','we','they','and','usually','always','often','that'): return 'read.f'
        tr=TR.get(t,''); g=bool(re.search(r'oku(du|muş)(m|k|n|nuz|lar)?\b',tr))
        if b in('he','she','officer','teacher','who') or any(q in o+' read '+s for q in GECMIS): return 'read.g'
        return 'read.g' if g and b in('i','we','they','you','people','finally','and') else 'read.f'
    return None
GECMIS=['finally read the sign','i read eight hundred','that i read it','read the whole book last night','read the introduction and almost']
TR={}
import glob
for f in glob.glob('/home/claude/b2/icerik/c*.json'):
    c=json.load(open(f,encoding='utf8')); q=lambda a,b:TR.__setitem__(a.replace('[','').replace(']','').replace('’',"'").replace('“','"').replace('”','"').strip(),b)
    for k in c['kelime']: q(k[4],k[5])
    for d in c['dugum']:
        for m in d['madde']: q(m[0],m[1])
        for e in d['kart']:
            for o in e['o']: q(o[0],o[1])
    for l in c['konusma']['s']: q(l[1],l[2])
D={}; R=[]; OKU=[]
sd=lambda p:re.sub(r'[ˈˌ]','',p)
for t,c in L.items():
    dil='en-gb' if c['v'][0]=='b' else 'en-us'; f=F.ham(t,dil); say={}
    for m in re.finditer(r"[A-Za-z']+",t):
        w=m[0].lower().strip("'")
        if w not in F.KEL: continue
        n=say.get(w,0); say[w]=n+1; k=ELLE.get(t,{}).get(f'{w}{n}') or karar(w,t[:m.start()],t[m.end():],t)
        DD=[F.A[q] for q in F.A if q.split('.')[0]==w]+F.EKS.get(w,[]); P='|'.join(sorted({re.escape(sd(d)) for d in DD},key=len,reverse=True)); M=re.findall(r'(?:(?<=^)|(?<=[ "]))(?:'+P+r')(?=[ .,!?;:"]|$)',sd(f)); su=M[n] if len(M)>n else '??'
        kisa=t if len(t)<130 else '…'+t[max(0,m.start()-50):m.end()+45]+'…'
        if w=='read': OKU.append((k,su,kisa,TR.get(t,'')[:70]))
        if k is None: continue
        if su=='??': 
            if dil=='en-us': R.append((w,su,k,kisa,t,n))
            continue
        if sd(F.A[k])!=su:
            e=lambda x:x.replace('ᵻ','ɪ').replace('ː','').replace('ɹə','ə')
            if e(sd(F.A[k]))==e(su): continue
            if w in('estimate','graduate','perfect','attribute','research','transfer','refund','closest','discount','transport','address','import','impact','decline','update','increase') and k.split('.')[1] in('i','s','f') and not (w in('estimate','graduate') and k.endswith('.i')) and w not in('decrease',): continue
            D.setdefault(t,[]).append([w,k,n]); R.append((w,su,k,kisa,t,n))
json.dump(D,open('/home/claude/b2/arac/duzelt.json','w'),ensure_ascii=False,indent=0)
json.dump([(t,w,n) for w,_,_,_,t,n in R],open('/tmp/r.json','w'),ensure_ascii=False)
for i,(w,su,k,q,t,n) in enumerate(sorted(R)): print(f'{w}: motor {su} -> {k} | {q}')
print('düzeltilecek cümle',len(D))

if 'oku' in sys.argv: [print(*o,sep=' | ') for o in sorted(OKU)]
