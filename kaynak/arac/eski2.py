import sys,json,os
B='/home/claude/b2/'
O=json.load(open(B+'dagitim/obek.json')) if os.path.exists(B+'dagitim/obek.json') else {}
for a in sys.argv[1:]:
    c=json.load(open(B+f'icerik/c{int(a):02d}.json',encoding='utf8')); s=c['konusma']; o=c['okuma']; y=c['yazma']
    print('KONUŞMA:',s['ad'],'|',s['yer'],'|',' / '.join(q[1] for q in s['s'][:4]),'…'); print('OKUMA:',o['ad'],'|',o['p'][0][0][:200],'…'); print('YAZMA:',y['g'],'| şart:',y['sart'],'| örnek:',y['ornek'])
    if a in O or str(int(a)) in O: print('30 EK KELİME:',', '.join(O[str(int(a))]))
