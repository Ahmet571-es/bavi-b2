"""Açıklama ve karşılık işi için şehir dökümü: python3 neden_bak.py N"""
import json,re,sys,os
sys.path.insert(0,'/home/claude/b2/arac'); from cila_bak import anlam,DUR,B
J=lambda t,n:json.load(open(B+f'icerik/{t}{n:02d}.json',encoding='utf8'))
def doldur(t,d): return re.sub(r'\{(\d)\}',lambda m:d[int(m[1])-1],t)
def metinler(n):
    m,g=J('m',n),J('g',n); L=[]
    for j,q in enumerate(m['s']):
        if q[0] in('fon','ses'): continue
        if q[0]=='?':
            for i,a in enumerate(q[2]): L.append((f'{j}.{i}',a[0],a[1])); L+= [(f'{j}.{i} cevap',a[3],a[4])] if len(a)>3 else []
        else: L.append((str(j),q[1],q[2]))
    T=[('m',L,m.get('sozluk') or {})]
    for z in(0,1):
        q=g['bosluk'][z]; T.append((f'z{z}',[(str(j),s,'') for j,s in enumerate(re.split(r'(?<=[.!?”"])\s+',doldur(q['t'],[b[0] for b in q['b']])))],{}))
    if os.path.exists(B+f'icerik/p{n:02d}.json'):
        p=J('p',n)
        for a,k in(('pa','acik'),('pt','turet')):
            q=p[k]; T.append((a,[(str(j),s,'') for j,s in enumerate(re.split(r'(?<=[.!?”"])\s+',doldur(q['t'],[b[1] if k=='turet' else b[0] for b in q['b']])))],{}))
    return T
if __name__=='__main__':
    n=int(sys.argv[1]); c,g,b=J('c',n),J('g',n),J('b',n); print(f'=== {n}. ŞEHİR. Düğümler: '+' / '.join(f"{d['ad']}: {d['soru']}" for d in c['dugum'])); print('1) GLOSS (altında dokununca çıkan Türkçeler; ? = sözlükte yok)')
    for k,L,ek in metinler(n):
        gor=set()
        for j,s,tr in L:
            print(f'[{k}] {j}',s,('| '+tr) if tr else ''); W=[]
            for w in re.findall(r"[A-Za-z][A-Za-z'’-]*",s):
                l=w.lower()
                if l in DUR or l in gor: continue
                gor.add(l); a=anlam(w,ek)
                if a is None and w[0].isupper(): continue
                W.append(f'{l}={a if a is not None else "?"}')
            if W: print('     ',' | '.join(W))
    print('\n2) KUR (dersteki “Şimdi sen kur” cümleleri)')
    for z in(0,1):
        for j,a in enumerate(g['ders'][z]):
            if a[0]=='kur': print(f'{z}.{j}',a[1],'→',a[2],'| fazladan parçalar:',', '.join(a[3]),'| kabul edilen başka:',' / '.join(a[4]) if len(a)>4 and a[4] else '-')
    print('\n3) BOSLUK (ilk seçenek doğru)')
    for z in(0,1):
        q=g['bosluk'][z]; t=q['t']; print(f'metin {z}:',re.sub(r'\{(\d)\}',r'__\1__',t))
        for i,x in enumerate(q['b']): print(f'   {z}, boşluk {i+1}: ',' / '.join(x))
    print('\n4) CIKAN (uzun okumadan düşen cümleler ve çevresi)')
    if b.get('uzun'):
        U=b['uzun']
        for i,(p,s) in enumerate(U['cikan']):
            t=U['p'][p][0]; k=t.index(s); print(f'{i}: …{t[max(0,k-230):k]}【{s}】{t[k+len(s):k+len(s)+200]}…')
        print('   fazla cümle:',U['fazla'])
    print('\n5) DON ('+('kelime dizerek' if n<=30 else 'yazarak')+')')
    for k in(0,1):
        for j,x in enumerate(c['dugum'][k]['don']+g['don'][k]): print(f'{k}.{j}',x[0],'→',x[1],'|',x[2])
    print('\n6) ALT (alıştırma cümleleri: Türkçe → cümle | fazladan parçalar | şimdiden kabul edilen)')
    for k in(0,1):
        for j,x in enumerate(c['dugum'][k]['madde']+g['madde'][k]):
            H={w.lower() for w in re.findall(r"[\w'-]+",x[0])}; ek=[w for w in dict.fromkeys(' '.join(x[2]).split()) if len(w)>1 and w.lower() not in H]
            print(f'{k}.{j}',x[1],'→',x[0].replace('[','').replace(']',''),'|',' '.join(ek) or '-','|',' / '.join(x[4]) if len(x)>4 and x[4] else '-')
