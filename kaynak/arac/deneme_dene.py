"""Deneme sınavı denetimi: python3 deneme_dene.py N …   |   anahtarsız döküm: python3 deneme_dene.py coz N"""
import json,re,sys,random
B='/home/claude/b2/icerik/'; wc=lambda s:len(re.sub(r'\{\d\}','x',s).split()); n2=lambda s:sum(2 if "'" in w and not re.search(r"'s$",w) else 1 for w in s.split())
norm=lambda t:re.sub(r'\s+',' ',re.sub(r"[^\w' ]",' ',t.replace('’',"'").lower())).strip()
def dene(n):
    H=[]; h=lambda *a:H.append(' '.join(map(str,a)))
    try: x=json.load(open(B+f't{n}.json',encoding='utf8'))
    except Exception as e: print(n,'okunamadı',e); return 1
    def ara(y,v,lo,hi):
        if not lo<=v<=hi: h(y,'uzunluk',v,(lo,hi))
    def sec(L,k,y):
        if len(L)!=k or len({q.lower().strip() for q in L})!=k: h(y,'seçenekler',L)
    def ned(s,y,lo=20,hi=190):
        if not isinstance(s,str) or not lo<=len(s)<=hi: h(y,'neden uzunluğu',len(s) if isinstance(s,str) else s)
    def ses(t,y,mx=58):
        if re.search(r'\d',t): h(y,'sesli metinde rakam',t[:60])
        if wc(t)>mx: h(y,'parça uzun',wc(t))
    for a in('secme','acik','turet'):
        q=x[a]; ara(a,wc(q['t']),135,185)
        if re.findall(r'\{(\d)\}',q['t'])!=list('12345678'): h(a,'boşluklar 1–8 sırayla')
        if len(q['b'])!=8 or len(q['n'])!=8: h(a,'8 cevap 8 neden')
        for i,b in enumerate(q['b']):
            if a=='secme': sec(b,4,f'secme {i+1}')
            else:
                c=b if a=='acik' else b[1:]
                if not 1<=len(c)<=3 or any(' ' in w for w in c): h(a,i+1,'tek kelimelik 1–3 cevap')
                if a=='turet' and (b[0]!=b[0].upper() or c[0].lower()==b[0].lower()): h('turet',i+1,'kök')
        [ned(s,a,15) for s in q['n']]
        if len(q['tr'])<350: h(a,'Türkçesi kısa')
        if re.search(r'\d',re.sub(r'\{\d\}','',q['t'])): h(a,'rakam')
    if len(x['es'])!=6: h('es 6')
    for i,e in enumerate(x['es']):
        if e['b'].count('____')!=1: h('es',i+1,'tek boşluk')
        for c in e['c']:
            if e['k'].lower() not in re.sub(r"'",' ',c.lower()).split() and e['k'].lower() not in c.lower().split(): h('es',i+1,'anahtar kelime yok',c)
            if not 2<=n2(c)<=5: h('es',i+1,c,n2(c),'kelime')
        ned(e['n'],'es',15)
    u=x['uzun']; ara('uzun',sum(map(wc,u['p'])),540,710)
    if len(u['soru'])!=6: h('uzun 6 soru')
    for q in u['soru']: sec(q[1],4,'uzun '+q[0][:30]); ned(q[2],'uzun')
    b=x['bosluk']; t=' '.join(b['p']); ara('bosluk',wc(t)+sum(map(wc,b['c'])),500,680)
    if re.findall(r'\{(\d)\}',t)!=list('123456') or len(b['c'])!=6 or len(b['n'])!=6: h('bosluk 6 boşluk, 6 cümle, 6 neden')
    e=x['esle']; ara('esle',sum(wc(m[1]) for m in e['metin']),540,720)
    if not 4<=len(e['metin'])<=5 or len(e['soru'])!=10: h('esle 4–5 metin 10 soru')
    if {q[1] for q in e['soru']}!=set(range(len(e['metin']))): h('esle her metin kullanılmalı')
    if len(x['d1'])!=8: h('d1 8')
    for i,q in enumerate(x['d1']): ara(f'd1.{i+1}',sum(wc(s[1]) for s in q['s']),58,105); [ses(s[1],f'd1.{i+1}',75) for s in q['s']]; sec(q['soru'][1],3,f'd1.{i+1}'); ned(q['soru'][2],'d1')
    d=x['d2']; t=' '.join(d['s']); ara('d2',wc(t),400,530); [ses(s,'d2') for s in d['s']]
    if len(d['not'])!=10: h('d2 10 not')
    son=-1
    for a,c in d['not']:
        if a.count('____')!=1: h('d2 tek ____',a)
        for z in c:
            if norm(z) not in norm(t) or not 1<=wc(z)<=3: h('d2 cevap kayıtta aynen yok ya da uzun',z)
        k=norm(t).find(norm(c[0]),max(son,0)); 
        if k<0: h('d2 sıra: cevap öncekinden sonra gelmeli',c[0])
        else: son=k
    d=x['d3']
    if len(d['s'])!=5 or len(d['cumle'])!=8 or len(d['c'])!=5 or len(set(d['c']))!=5 or not all(0<=c<8 for c in d['c']) or len(d['n'])!=5: h('d3 5 konuşan, 8 cümle, 5 farklı cevap, 5 neden')
    for i,(g,L) in enumerate(d['s']): ara(f'd3.{i+1}',sum(map(wc,L)),78,120); [ses(s,'d3') for s in L]
    d=x['d4']; ara('d4',sum(wc(s[1]) for s in d['s']),570,760); [ses(s[1],'d4') for s in d['s']]
    if len(d['soru'])!=7: h('d4 7 soru')
    for q in d['soru']: sec(q[1],3,'d4 '+q[0][:30]); ned(q[2],'d4')
    y=x['yazma']; ara('deneme',wc(y['deneme']['ornek']),140,200)
    if len(y['deneme']['not'])!=3 or len(y['secmeli'])!=3: h('yazma: 3 not, 3 seçmeli')
    for q in y['secmeli']: ara('seçmeli '+q['tur'],wc(q['ornek']),140,200)
    k=x['konusma']
    if len(k['b1'])!=6 or not k['b2'] or len(k['b3']['madde'])!=5 or len(k['b4'])!=4: h('konuşma bölümleri')
    print(f'--- deneme {n} HATA {len(H)}'); [print('  HATA',q) for q in H]; return len(H)
def coz(n):
    x=json.load(open(B+f't{n}.json',encoding='utf8')); r=random.Random(n)
    def S(L): L=L[:]; r.shuffle(L); return ' | '.join(f'{c}) {v}' for c,v in zip('ABCDEFGH',L))
    print('PART 1\n'+x['secme']['t']); [print(i+1,S(b)) for i,b in enumerate(x['secme']['b'])]
    print('\nPART 2\n'+x['acik']['t']); print('\nPART 3\n'+x['turet']['t']); [print(i+1,b[0]) for i,b in enumerate(x['turet']['b'])]
    print('\nPART 4'); [print(i+1,e['a'],'|',e['k'],'|',e['b']) for i,e in enumerate(x['es'])]
    print('\nPART 5\n'+'\n'.join(x['uzun']['p'])); [print(i+1,q[0],S(q[1])) for i,q in enumerate(x['uzun']['soru'])]
    print('\nPART 6\n'+'\n'.join(x['bosluk']['p'])); print(S(x['bosluk']['c']+[x['bosluk']['fazla']]).replace(' | ','\n'))
    print('\nPART 7'); [print(c+')',m[0],':',m[1]) for c,m in zip('ABCDE',x['esle']['metin'])]; [print(i+1,q[0]) for i,q in enumerate(x['esle']['soru'])]
    print('\nLISTENING 1'); [print(i+1,q['durum'],'\n  ',' / '.join(f'{a}: {b}' for a,b in q['s']),'\n  ',q['soru'][0],S(q['soru'][1])) for i,q in enumerate(x['d1'])]
    print('\nLISTENING 2',x['d2']['durum'],'\n',' '.join(x['d2']['s'])); [print(i+1,q[0]) for i,q in enumerate(x['d2']['not'])]
    print('\nLISTENING 3',x['d3']['durum']); [print('Speaker',i+1,':',' '.join(L)) for i,(g,L) in enumerate(x['d3']['s'])]; [print(c,s) for c,s in zip('ABCDEFGH',x['d3']['cumle'])]
    print('\nLISTENING 4',x['d4']['durum']); [print(x['d4']['kim'][i][0]+':',s) for i,s in x['d4']['s']]; [print(i+1,q[0],S(q[1])) for i,q in enumerate(x['d4']['soru'])]
if __name__=='__main__':
    if sys.argv[1]=='coz': coz(int(sys.argv[2]))
    else: print('TOPLAM HATA',sum(dene(int(a)) for a in sys.argv[1:]))
