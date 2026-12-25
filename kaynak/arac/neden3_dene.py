"""85–144 için f dosyası denetimi (kur, bosluk, don): python3 neden3_dene.py N …"""
import json,re,sys,os
B='/home/claude/b2/icerik/'; J=lambda t,n:json.load(open(B+f'{t}{n:02d}.json',encoding='utf8')); top=0
for n in map(int,sys.argv[1:]):
    H=[]
    try: e=J('f',n); g=J('g',n)
    except Exception as x: print(n,'okunamadı',x); top+=1; continue
    def ned(ad,s):
        if not isinstance(s,str) or not 25<=len(s)<=190: H.append(f'{ad}: 25 ile 190 harf arası olmalı ({len(s) if isinstance(s,str) else s})'); return
        if re.search(r'[—–]| - ',s): H.append(f'{ad}: çizgi kullanma')
        if not re.search(r'[çğışöüÇĞİŞÖÜ]',s): H.append(f'{ad}: Türkçe görünmüyor')
        if s.count('“')!=s.count('”') or '"' in s: H.append(f'{ad}: tırnak “…” olmalı')
        if re.search(r'doğru cevap (bu|budur)',s,re.I): H.append(f'{ad}: gerekçe değil')
    if set(e)!={'n','kur','bosluk','don'} or e['n']!=n: print(n,'alanlar: n kur bosluk don olmalı',list(e)); top+=1; continue
    K={f'{z}.{j}' for z in(0,1) for j,a in enumerate(g['ders'][z]) if a[0]=='kur'}
    if set(e['kur'])!=K: H.append('kur anahtarları olmalı: '+' '.join(sorted(K)))
    for k,s in e['kur'].items(): ned('kur '+k,s)
    if [len(x) for x in e['bosluk']]!=[len(q['b']) for q in g['bosluk']]: H.append('bosluk sayısı')
    for z,L in enumerate(e['bosluk']):
        for i,s in enumerate(L): ned(f'bosluk {z}.{i}',s)
    D={f'{k}.{j}' for k in(0,1) for j in range(6)}
    if set(e['don'])!=D: H.append('don anahtarları 0.0–0.5 ve 1.0–1.5 olmalı')
    for k,s in e['don'].items(): ned('don '+k,s)
    T=list(e['kur'].values())+list(e['don'].values())+[s for L in e['bosluk'] for s in L]
    if len(set(T))<len(T): H.append('aynı gerekçe birden çok yerde')
    print(n,'HATA',len(H)); [print('  ',h) for h in H]; top+=len(H)
print('TOPLAM HATA',top)
