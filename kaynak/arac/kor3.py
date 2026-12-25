"""85–144 kör sınavı.  python3 kor3.py sor c|g|b|v|p|m|x N → anahtarsız soru kâğıdı   |   python3 kor3.py bak TÜR N → kor3/<tür>N.txt cevaplarını anahtarla karşılaştırır
Cevap dosyası: her satır "no: cevap". Şıklıda harf (birden çok şık savunulabiliyorsa hepsi: "12: ac"), boşlukta yazdığın kelimeler ("14: which / that")."""
import sys,json,random,re,os
B='/home/claude/b2/'; m,t,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(B+'kor3',exist_ok=True)
J=lambda t:json.load(open(B+f'icerik/{t}{n:02d}.json' if t!='t' else B+f'icerik/t{n}.json',encoding='utf8')); c=J(t); R=random.Random(n*7919+ord(t)*31); Q=[]; U=[]
def q(tur,soru,ek,d,y): L=[d]+list(y); R.shuffle(L); Q.append((tur,soru,ek,L,'abcdefghij'[L.index(d)])); return len(Q)
def y(tur,soru,ek,cev): Q.append((tur,soru,ek,[],cev)); return len(Q)
hd=lambda s:re.search(r'\[([^\]]+)\]',s)[1]; bs=lambda s:re.sub(r'\[[^\]]+\]','____',s)
def cloze(ad,T,b): U.append(f'\n### {ad}\n{T}')
if t=='c':
    for k in c['kelime']: q('kelime',bs(k[4]),k[5],hd(k[4]),k[6])
    for d in c['dugum']:
        for x in d['madde']: q('madde',bs(x[0]),x[1],hd(x[0]),x[2])
        for a,b,i,*z in d['don']: y('yeniden yaz',a,i,[b]+(z[0] if z else []))
    s=c['konusma']; U.append('KONUŞMA: '+s['yer']); R0=dict((i,w) for i,w in s['rol'])
    for i,(a,b,_) in enumerate(s['s']):
        if i in R0: U.append(f"  {s['kim'][a][0]}: << {q('cevap','KONUŞMA satır '+str(i+1),'',b,R0[i])}. soru >>")
        else: U.append(f"  {s['kim'][a][0]}: {b}")
    for x in s['soru']: q('konuşma sorusu',x[0],'',x[1][0],x[1][1:])
    U.append('\nOKUMA: '+c['okuma']['ad']); U+=['  '+p[0] for p in c['okuma']['p']]
    for x in c['okuma']['soru']: q('okuma',x[0],'',x[1][0],x[1][1:])
if t=='g':
    for z in (0,1):
        for A in c['ders'][z]:
            if A[0]=='kesfet': q('keşfet',A[1],' // '.join(o[0] for o in A[2]),A[3][0],A[3][1:])
            if A[0]=='sor': q('sor',bs(A[1]),A[2],hd(A[1]),[a for a,_ in A[3]])
            if A[0]=='durum': q('durum',A[1],'',A[2][0][0],[A[2][1][0]])
            if A[0]=='dolasik': q('doğru cümle mi?',A[1],A[2],'doğru' if A[3] else 'yanlış',['yanlış' if A[3] else 'doğru'])
        for x in c['madde'][z]: q('madde',bs(x[0]),x[1],hd(x[0]),x[2])
        b=c['bosluk'][z]; U.append(f"METİN {z+1}: {b['t']}\n   ({b['tr']})")
        for i,x in enumerate(b['b']): q(f'metin{z+1}',f'boşluk {i+1}','',x[0],x[1:])
        a=c['ayir'][z]
        for x,i in a['k']: q('sepet',x,a['yon'],a['sepet'][i],[s for j,s in enumerate(a['sepet']) if j!=i])
        for a1,b1,i1,*z1 in c['don'][z]: y('yeniden yaz',a1,i1,[b1]+(z1[0] if z1 else []))
def dinle(d):
    U.append('DİNLEME: '+d['ad']); U.extend(f"  {d['kim'][i][0]}: {a}" for i,a,_ in d['s'])
    for x in d['soru']: q('dinleme',x[0],'',x[1][0],x[1][1:])
def cikar(ad,P,CK,fazla):
    P=P[:]; L=[z for _,z in CK]+[fazla]; S=sorted(range(len(CK)),key=lambda i:(CK[i][0],P[CK[i][0]].index(CK[i][1]))); K=L[:]; R.shuffle(K)
    for no,i in enumerate(S): p,z=CK[i]; P[p]=P[p].replace(z,f'[[BOŞLUK {no+1}]]'); Q.append(('cümle',f'BOŞLUK {no+1}','',K if no==0 else ['(yukarıdaki cümleler)'],'abcdefgh'[K.index(z)]))
    U.append(f'\n{ad}'); U.extend('  '+p for p in P)
if t=='b':
    d=c['dinleme']; dinle(d)
    for a,z in d['not']: y('not',a,'(duyulan söz, 1–3 kelime)',[z])
    u=c['uzun']; cikar('UZUN OKUMA (4 cümle çıkarılmış): '+u['ad'],[p[0] for p in u['p']],u['cikan'],u['fazla'])
    for x in u['soru']: q('okuma',x[0],'',x[1][0],x[1][1:])
    U.append('\nROL: '+c['rol']['yer']); U.extend(f'  {a[0]}  [sen: {a[2]}] → {a[3]}' for a in c['rol']['s'])
if t=='v':
    p=c['panel']; U.append('SOHBET: '+p['ad']+' | '+p['durum']); U.extend(f"  {p['kim'][i][0]}: {a}" for i,a,_ in p['s'])
    for a,i,_ in p['kimdi']: q('kim dedi?',a,'',p['kim'][i][0],[k[0] for j,k in enumerate(p['kim']) if j!=i])
    for x in p['soru']: q('sohbet',x[0],'',x[1][0],x[1][1:])
    e=c['esle']; U.append('\nDÖRT METİN: '+e['ad']); U.extend(f"  {h}. {a}: {b}" for h,(a,b,_) in zip('ABCD',e['metin']))
    for a,i,_ in e['soru']: Q.append(('hangi metin? (a–d)',a,'',[],['abcd'[i]]))
def sinav(c):
    cloze('SEÇ',c['secme']['t'],0)
    for i,b in enumerate(c['secme']['b']): q('SEÇ boşluk '+str(i+1),'','',b[0],b[1:])
    cloze('TEK KELİME',c['acik']['t'],0)
    for i,b in enumerate(c['acik']['b']): y('TEK KELİME boşluk '+str(i+1),'','(olabilecek bütün kelimeleri yaz)',b)
    cloze('TÜRET',c['turet']['t'],0)
    for i,b in enumerate(c['turet']['b']): y('TÜRET boşluk '+str(i+1),b[0],'',b[1:])
    for e in c['es']: y('AYNI ANLAM (2–5 kelime)',f"{e['a']}  →  {e['b']}",e['k'],e['c'])
if t=='p': sinav(c)
if t=='t':
    sinav(c); U.append('\nUZUN: '+c['uzun']['ad']); U.extend('  '+p for p in c['uzun']['p'])
    for x in c['uzun']['soru']: q('uzun',x[0],'',x[1][0],x[1][1:])
    b=c['bosluk']; U.append('\nDÜŞEN CÜMLELER: '+b['ad']); U.extend('  '+p for p in b['p']); K=b['c']+[b['fazla']]; R.shuffle(K); U.append('  Cümleler: '+' / '.join(f'{h}) {s}' for h,s in zip('abcdefg',K)))
    for i,s in enumerate(b['c']): Q.append((f'cümle boşluk {i+1}','','',[],['abcdefg'[K.index(s)]]))
    e=c['esle']; U.append('\nHANGİ METİN: '+e['ad']); U.extend(f'  {h}. {a}: {b2}' for h,(a,b2,*_) in zip('ABCDE',e['metin']))
    for a,i,_ in e['soru']: Q.append(('hangi metin?',a,'',[],['abcde'[i]]))
    for i,d in enumerate(c['d1']): U.append(f"\nKAYIT {i+1}: {d['durum']} "+' / '.join(f'{a}: {b2}' for a,b2 in d['s'])); q(f'kayıt {i+1}',d['soru'][0],'',d['soru'][1][0],d['soru'][1][1:])
    U.append('\nKONUŞMA: '+c['d2']['durum']+' '+' '.join(c['d2']['s']))
    for a,z in c['d2']['not']: y('not',a,'(duyulan söz)',z)
    d=c['d3']; U.append('\nBEŞ KONUŞAN: '+d['durum']); U.extend(f'  {i+1}: '+' '.join(L) for i,(g,L) in enumerate(d['s'])); U.append('  Cümleler: '+' / '.join(f'{h}) {s}' for h,s in zip('abcdefgh',d['cumle'])))
    for i,k in enumerate(d['c']): Q.append((f'konuşan {i+1}','','',[],['abcdefgh'[k]]))
    d=c['d4']; U.append('\nRÖPORTAJ: '+d['durum']); U.extend(f"  {d['kim'][i][0]}: {a}" for i,a in d['s'])
    for x in d['soru']: q('röportaj',x[0],'',x[1][0],x[1][1:])
if t=='m':
    U.append(c['ad']+' | '+c['yer'])
    for s in c['s']:
        if s[0]=='?': k=q('seçim',s[1],'',s[2][0][0],[x[0] for x in s[2][1:]]); U.append(f'  << {k}. seçim: {s[1]} >>')
        elif s[0] not in('fon','ses'): U.append(f'  {s[0]}: {s[1]}')
    for x in c['soru']: q('soru',x[0],'',x[1][0],x[1][1:])
if m=='sor':
    print('\n'.join(U)); print()
    for i,(a,s,e,L,_) in enumerate(Q,1): print(f'{i} [{a}] {s}'+(f' | {e}' if e else '')+(' || '+' / '.join(f'{h}) {z}' for h,z in zip('abcdefgh',L)) if L else ''))
else:
    nz=lambda s:re.sub(r"\s+",' ',re.sub(r"[^a-z' ]",' ',s.lower().replace('’',"'"))).strip()
    KS=[("can't",'can not'),('cannot','can not'),("won't",'will not'),("n't",' not'),("'re",' are'),("'ve",' have'),("'ll",' will'),("i'm",'i am'),("it's",'it is'),("'d",' would')]
    def ac(s):
        s=nz(s)
        for a,b in KS: s=s.replace(a,b)
        return s
    A={}
    for l in open(B+f'kor3/{t}{n}.txt',encoding='utf8'):
        g=re.match(r'\s*(\d+)\s*[:=]\s*(.+?)\s*$',l)
        if g: A[int(g[1])]=g[2]
    f=0
    for i,(a,s,e,L,d) in enumerate(Q,1):
        v=A.get(i,'')
        if isinstance(d,str): ok=v.strip().lower()==d
        else: V=[x for x in re.split(r'\s*/\s*',v) if x]; ok=bool(V) and all(any(ac(x)==ac(k) for k in d) for x in V)
        if not ok: f+=1; print(f"{i} [{a}] {s} | {e}\n    senin: {v or '-'}  anahtar: {d if isinstance(d,str) else ' / '.join(d)}   "+' / '.join(f'{h}) {z}' for h,z in zip('abcdefgh',L)))
    print(f'{t}{n}: {len(Q)} soru, farklı {f}')
