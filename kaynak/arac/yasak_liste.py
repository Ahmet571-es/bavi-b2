import json,sys,re
a,b=int(sys.argv[1]),int(sys.argv[2])
for n in range(a,b+1):
    c=json.load(open(f'/home/claude/b2/icerik/c{n:02d}.json',encoding='utf8')); print(f'== {n}')
    for k in c['kelime']:
        t=re.search(r'\[([^\]]+)\]',k[4])[1]
        print(f"{k[0]} ({k[2]}) = {k[1]} | {k[4]} | {k[5]}")
