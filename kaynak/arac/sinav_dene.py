import json,re,sys,os
B='/home/claude/b2/icerik/'; top=0; n2=lambda s:sum(2 if "'" in w and not re.search(r"'s$",w) else 1 for w in s.split())
for n in map(int,sys.argv[1:]):
    H=[]; f=B+f'p{n:02d}.json'
    try: p=json.load(open(f,encoding='utf8'))
    except Exception as x: print(n,'okunamadı',x); top+=1; continue
    for a in('acik','turet'):
        q=p[a]; L=re.findall(r'\{(\d)\}',q['t']); k=len(re.sub(r'\{\d\}','x',q['t']).split())
        if L!=list('12345678'): H.append(a+': boşluklar 1–8 sırayla olmalı')
        if not 130<=k<=185: H.append(f'{a}: {k} kelime')
        if len(q['b'])!=8 or len(q['n'])!=8: H.append(a+': 8 cevap, 8 neden')
        if len(q['tr'])<350: H.append(a+': Türkçesi kısa')
        for i,b in enumerate(q['b']):
            c=b if a=='acik' else b[1:]
            if not c or len(c)>3 or any(' ' in x or x!=x.strip() for x in c): H.append(f'{a} {i+1}: tek kelimelik 1–3 cevap')
            if a=='turet' and (b[0]!=b[0].upper() or c[0].lower()==b[0].lower()): H.append(f'turet {i+1}: kök büyük harf, cevap değişmiş olmalı')
    if a=='turet' and sum(bool(re.match(r'(un|in|im|dis|ir|il|mis|non)',b[1].lower())) and not re.match(r'(un|in|im|dis|ir|il|mis|non)',b[0].lower()) for b in p['turet']['b'])<2: H.append('turet: en az iki olumsuz önek')
    if n>84:
        q=p.get('secme')
        if not q: H.append('secme yok')
        else:
            L=re.findall(r'\{(\d)\}',q['t']); k=len(re.sub(r'\{\d\}','x',q['t']).split())
            if L!=list('12345678'): H.append('secme: boşluklar 1–8 sırayla olmalı')
            if not 130<=k<=185: H.append(f'secme: {k} kelime')
            if len(q['b'])!=8 or len(q['n'])!=8: H.append('secme: 8 soru, 8 neden')
            for i,b in enumerate(q['b']):
                if len(b)!=4 or len({x.lower().strip() for x in b})!=4: H.append(f'secme {i+1}: 4 farklı seçenek')
            if len(q['tr'])<350: H.append('secme: Türkçesi kısa')
            for x in q['n']:
                if len(x)>150 or len(x)<20: H.append('secme neden uzunluğu: '+x[:40])
            if re.search(r'\d',re.sub(r'\{\d\}','',q['t'])): H.append('secme: rakam var')
    if len(p['es'])!=6: H.append('es: 6 madde')
    for i,e in enumerate(p['es']):
        if e['b'].count('____')!=1: H.append(f'es {i+1}: tek boşluk')
        for c in e['c']:
            if e['k'].lower() not in c.lower().split() and e['k'].lower() not in re.sub(r"'",' ',c.lower()).split(): H.append(f'es {i+1}: anahtar kelime “{c}” içinde yok')
            if not 2<=n2(c)<=5: H.append(f'es {i+1}: “{c}” {n2(c)} kelime')
        if len(e['n'])>125: H.append(f'es {i+1}: neden uzun')
    if re.search(r'\d',re.sub(r'\{\d\}','',p['acik']['t']+p['turet']['t'])): H.append('rakam var')
    for x in p['acik']['n']+p['turet']['n']:
        if len(x)>125: H.append('neden uzun: '+x[:40])
    print(f'{n}: HATA {len(H)}'); [print('  ',h) for h in H]; top+=len(H)
print('TOPLAM HATA',top)
