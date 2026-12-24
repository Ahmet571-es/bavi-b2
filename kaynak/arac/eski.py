import sys,json
for a in sys.argv[1:]:
    c=json.load(open(f'/home/claude/b2/icerik/c{int(a):02d}.json',encoding='utf8'))
    for d in c['dugum']:
        print('\n## DÜĞÜM:',d['ad'],'|',d['soru'])
        for k in d['kart']: print(' KART',k['b'],':',k['m'],('YANLIŞ: '+k['y']) if 'y' in k else '',' // '.join(o[0] for o in k['o']))
        for m in d['madde']: print(' -',m[0],'(yanlış:',', '.join(m[2])+')')
        for x in d['don']: print(' DÖN',x[0],'→',x[1],'|',x[2])
