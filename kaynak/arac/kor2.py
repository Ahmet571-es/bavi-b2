"""Sürüm 2 kör sınavı. python3 kor2.py sor g|m|b N -> anahtarsız sorular; python3 kor2.py bak g|m|b N -> kor2/<t>NN.txt cevaplarını anahtarla karşılaştırır.
Cevap dosyası: "no: harf" ; birden çok şık savunulabiliyorsa hepsi ("12: ac"). not (n) sorularında "no: kelime"."""
import sys,json,random,re
B='/home/claude/b2/'; m,t,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); c=json.load(open(B+f'icerik/{t}{n:02d}.json',encoding='utf8')); R=random.Random(n*7919+ord(t)); Q=[]; UST=[]
def q(tur,soru,ek,d,y): L=[d]+list(y); R.shuffle(L); Q.append((tur,soru,ek,L,'abcdefgh'[L.index(d)]))
hd=lambda s:re.search(r'\[([^\]]+)\]',s)[1]; bs=lambda s:re.sub(r'\[[^\]]+\]','____',s)
if t=='g':
    for z in (0,1):
        for A in c['ders'][z]:
            if A[0]=='kesfet': q('keşfet',A[1],' // '.join(o[0] for o in A[2]),A[3][0],A[3][1:])
            if A[0]=='sor': q('sor',bs(A[1]),A[2],hd(A[1]),[a for a,_ in A[3]])
            if A[0]=='durum': q('durum',A[1],'',A[2][0][0],[A[2][1][0]])
            if A[0]=='dolasik': q('doğru cümle mi?',A[1],A[2],'doğru' if A[3] else 'yanlış',['yanlış' if A[3] else 'doğru'])
        for x in c['madde'][z]: q('madde',bs(x[0]),x[1],hd(x[0]),x[2])
        b=c['bosluk'][z]; UST.append(f"METİN {z+1}: {b['t']}\n   ({b['tr']})")
        for i,x in enumerate(b['b']): q(f'metin{z+1}',f'boşluk {i+1}','',x[0],x[1:])
        a=c['ayir'][z]
        for x,i in a['k']: q('sepet',x,a['yon'],a['sepet'][i],[s for j,s in enumerate(a['sepet']) if j!=i])
if t=='m':
    UST.append(c['ad']+' | '+c['yer'])
    for s in c['s']:
        if s[0]=='?': q('seçim',s[1],'',s[2][0][0],[x[0] for x in s[2][1:]]); UST.append(f'  << {len(Q)}. seçim: {s[1]} >>')
        elif s[0] not in('fon','ses'): UST.append(f'  {s[0]}: {s[1]}')
    for x in c['soru']: q('soru',x[0],'',x[1][0],x[1][1:])
if t=='b':
    d=c['dinleme']; UST.append('DİNLEME: '+d['ad']); UST+=[f"  {d['kim'][i][0]}: {a}" for i,a,_ in d['s']]
    for x in d['soru']: q('dinleme',x[0],'',x[1][0],x[1][1:])
    for a,z in d['not']: Q.append(('not',a,'(duyulan kelimeyi yaz)',[],z))
    if 'uzun' in c:
        u=c['uzun']; P=[p[0] for p in u['p']]; L=[z for _,z in u['cikan']]+[u['fazla']]; S=sorted(range(4),key=lambda i:(u['cikan'][i][0],P[u['cikan'][i][0]].index(u['cikan'][i][1]))); K=L[:]; R.shuffle(K)
        for no,i in enumerate(S): p,z=u['cikan'][i]; P[p]=P[p].replace(z,f'[[BOŞLUK {no+1}]]'); Q.append(('cümle',f'BOŞLUK {no+1}','',K if no==0 else ['(yukarıdaki cümleler)'],'abcde'[K.index(z)]))
        UST.append('\nUZUN OKUMA (4 cümle çıkarılmış): '+u['ad']); UST+=['  '+p for p in P]
        for x in u['soru']: q('okuma',x[0],'',x[1][0],x[1][1:])
    for k in c.get('obek',[]): q('kelime',bs(k[4]),k[5],hd(k[4]),k[6])
if m=='sor':
    print('\n'.join(UST)); print()
    for i,(a,s,e,L,_) in enumerate(Q,1): print(f'{i} [{a}] {s}'+(f' | {e}' if e else '')+(' || '+' / '.join(f'{h}) {z}' for h,z in zip('abcdefgh',L)) if L else ''))
else:
    A={}
    for l in open(B+f'kor2/{t}{n:02d}.txt',encoding='utf8'):
        for g in re.findall(r"(\d+)\s*[:=]\s*([^\d:=\n]+?)(?=\s+\d+\s*[:=]|\s*$)",l.strip()): A[int(g[0])]=g[1].strip().strip(',;').lower()
    f=0
    for i,(a,s,e,L,d) in enumerate(Q,1):
        v=A.get(i,'')
        if v!=d.lower(): f+=1; print(f"{i} [{a}] {s} | {e}\n    senin: {v or '-'}  anahtar: {d}   "+' / '.join(f'{h}) {z}' for h,z in zip('abcdefgh',L)))
    print(f'{t}{n:02d}: {len(Q)} soru, farklı {f}')
