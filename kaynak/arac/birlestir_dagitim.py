import re,json,collections
D='/home/claude/b2/dagitim/'; W={}
for l in('A','B1','B2'):
    for s in open(D+l+'.txt',encoding='utf8'):
        m=re.match(r'(\d+)\s*:\s*(.+)$',s.strip())
        if m: W[int(m[1])]=[w.strip() for w in m[2].split(',')]
YENI=json.load(open(D+'yeni.json')) if __import__('os').path.exists(D+'yeni.json') else {}
for k,v in YENI.items():
    n,w=k.split(':'); n=int(n); i=W[n].index(w); W[n][i]=v
c=collections.defaultdict(list)
for n in sorted(W):
    for w in W[n]: c[w if w in('May','March') else w.lower()].append(n)
for w,ns in c.items():
    if len(ns)>1: print('TEKRAR',w,ns)
print(len(W),sum(map(len,W.values())),len(c), {n:len(v) for n,v in W.items() if len(v)!=40})
json.dump({str(n):W[n] for n in sorted(W)},open(D+'sehirler.json','w'),ensure_ascii=False)
