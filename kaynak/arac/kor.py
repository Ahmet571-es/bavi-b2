"""Kör sınav. python3 kor.py sor N  -> şıkları karışık soruları anahtarsız basar.  python3 kor.py bak N  -> kor/cN.txt cevaplarını anahtarla karşılaştırır.
Cevap dosyası: her satır "no: harf" ; birden çok şık savunulabiliyorsa hepsi yazılır ("12: ac")."""
import sys,json,random,re
B='/home/claude/b2/'; m,n=sys.argv[1],int(sys.argv[2]); c=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8')); R=random.Random(n*7919); Q=[]
def q(tur,soru,ek,d,y): L=[d]+list(y); R.shuffle(L); Q.append((tur,soru,ek,L,'abcd'[L.index(d)]))
hd=lambda s:re.search(r'\[([^\]]+)\]',s)[1]; bs=lambda s:re.sub(r'\[[^\]]+\]','____',s)
for k in c['kelime']: q('K',bs(k[4]),k[5],hd(k[4]),k[6])
for d in c['dugum']:
    for x in d['madde']: q('D',bs(x[0]),x[1],hd(x[0]),x[2])
s=c['konusma']
for i,w in s['rol']: q('R',s['s'][i-1][1],'(ne cevap verilir?)',s['s'][i][1],w)
for x in s['soru']: q('S',x[0],'',x[1][0],x[1][1:])
for x in c['okuma']['soru']: q('O',x[0],'',x[1][0],x[1][1:])
if m=='sor':
    print('KONUŞMA:',s['yer']); [print(' ',s['kim'][a][0]+':',b) for a,b,_ in s['s']]; print('\nOKUMA:',c['okuma']['ad']); [print(' ',p[0]) for p in c['okuma']['p']]; print()
    for i,(t,a,b,L,_) in enumerate(Q,1): print(f"{i} {a}"+(f" | {b}" if b else '')+' || '+' / '.join(f'{h}) {z}' for h,z in zip('abcd',L)))
else:
    A={}
    for l in open(B+f'kor/c{n:02d}.txt',encoding='utf8'):
        for g in re.findall(r'(\d+)\s*[:=]\s*([a-d]+)',l): A[int(g[0])]=g[1]
    f=0
    for i,(t,a,b,L,d) in enumerate(Q,1):
        v=A.get(i,'')
        if v!=d: f+=1; print(f"{i} [{t}] {a} | {b}\n    senin: {v or '-'}  anahtar: {d}   "+' / '.join(f'{h}) {z}' for h,z in zip('abcd',L)))
    print(f'şehir {n}: {len(Q)} soru, farklı {f}')
