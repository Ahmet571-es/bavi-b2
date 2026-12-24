"""Cila işi için şehir dökümü: python3 cila_bak.py N — dokununca çıkan Türkçeler, rol cevapları, konuşma seçenekleri, dönüştürmeler."""
import json,re,sys
B='/home/claude/b2/'; SOZ=json.load(open(B+'site/v/sozluk.json',encoding='utf8'))
DUR=set("the a an and of to in is it i you he she we they my your his her our their was were be am are been at on for with that this these those not no don't doesn't didn't isn't aren't wasn't weren't it's i'm you're he's she's we're they're i've i'll i'd or but so as if do does did have has had me him us them".split())
def anlam(w,ek):
    w=re.sub(r"'s$|'$",'',w.lower().replace('’',"'")); E={k.lower():v for k,v in ek.items()}; d=[w]
    for r,y in((r'ies$','y'),(r'es$',''),(r's$',''),(r'ied$','y'),(r'ed$',''),(r'ed$','e'),(r'(.)\1ed$',r'\1'),(r'ing$',''),(r'ing$','e'),(r'(.)\1ing$',r'\1'),(r'ily$','y'),(r'ly$',''),(r'er$',''),(r'r$',''),(r'est$',''),(r'iest$','y'),(r'ier$','y')):
        if re.search(r,w): d.append(re.sub(r,y,w))
    d=[w]+sorted(set(d[1:])-{w},key=lambda k:-len(k))
    for k in d:
        if k in E: return E[k]
    for k in d:
        if k in SOZ['k']: return SOZ['k'][k]
        if k in SOZ['b']: return SOZ['k'].get(SOZ['b'][k],'')
    return None
def metinler(n):
    c=json.load(open(B+f'icerik/c{n:02d}.json',encoding='utf8')); b=json.load(open(B+f'icerik/b{n:02d}.json',encoding='utf8')); og=c['okuma'].get('sozluk',{})
    T=[('o',[p[0] for p in c['okuma']['p']],og),('s',[x[1] for x in c['konusma']['s']],og),('n',[x[1] for x in b['dinleme']['s']],{}),('r',[x[0] for x in b['rol']['s']],{})]
    if b['rol'].get('uzun'): T.append(('ru',[b['rol']['uzun']['ornek']],{}))
    if b.get('uzun'): T.append(('u',[p[0] for p in b['uzun']['p']],b['uzun'].get('sozluk',{})))
    return c,b,T
if __name__=='__main__':
    n=int(sys.argv[1]); c,b,T=metinler(n); print(f'=== {n}. ŞEHİR — 1) GLOSS (metin kodu, cümle, altında dokununca çıkan Türkçeler; ? = sözlükte yok)')
    for k,L,ek in T:
        gor=set()
        for p in L:
            print(f'[{k}]',p); W=[]
            for w in re.findall(r"[A-Za-z][A-Za-z'’-]*",p):
                l=w.lower()
                if l in DUR or l in gor: continue
                gor.add(l); a=anlam(w,ek)
                if a is None and w[0].isupper(): continue
                W.append(f'{l}={a if a is not None else "?"}')
            print('    ',' | '.join(W))
    print('\n2) ROLALT (rol cevapları)'); [print(j,'|',x[3],'|',x[4]) for j,x in enumerate(b['rol']['s'])]
    print('\n3) ROLYAN (konuşma; * = oyuncunun söyleyeceği satır ve şimdiki iki yanlış seçenek)'); R={r[0]:r[1] for r in c['konusma']['rol']}
    for j,x in enumerate(c['konusma']['s']): print('*' if j in R else ' ',j,x[1],('   YANLIŞLAR: '+' / '.join(R[j])) if j in R else '')
    print('\n4) DONALT ('+('kelime dizerek' if n<=30 else 'yazarak')+')'); g=json.load(open(B+f'icerik/g{n:02d}.json',encoding='utf8'))
    for k in(0,1):
        for j,x in enumerate(c['dugum'][k]['don']+g['don'][k]): print(f'{k}.{j}',x[0],'→',x[1],'|',x[2])
