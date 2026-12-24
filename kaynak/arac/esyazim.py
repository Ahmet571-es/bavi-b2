"""Eş yazımlı kelimelerin geçtiği cümleleri ve ses motorunun seçtiği okunuşu listeler."""
import json,re,sys,glob; sys.path.insert(0,'/home/claude/b2/arac')
import fonem as F
L=[json.loads(l) for l in open('/home/claude/b2/uretim/liste.jsonl',encoding='utf8')]
KEL=set(F.KEL)|set('lives reads bows rows tears winds wound does learned used second sewer invalid'.split())-{'does','second','used','learned'}
sade=lambda p:re.sub(r"[ˈˌ.,!?;:\"]",'',p)
gr={}
def bul(x,f,s):
    D=[F.A[k] for k in F.A if k.split('.')[0]==x]+F.EKS.get(x,[]); R='|'.join(sorted({re.escape(sade(d)) for d in D},key=len,reverse=True)) or '§'
    M=re.findall(r'(?:(?<=^)|(?<= ))(?:'+R+r')(?=[ ]|$)',sade(f)); return M[s] if len(M)>s else '??'
for c in L:
    if c['w']: continue
    P=F.ham(c['t'],'en-us').split(' '); w=[re.sub(r"[^a-z']",'',x) for x in c['t'].lower().split()]
    say={}
    for i,x in enumerate(w):
        if x in KEL:
            s=say.get(x,0); say[x]=s+1
            gr.setdefault(x,{}).setdefault(sade(P[i]) if len(P)==len(w) else bul(x,c['f'],s),[]).append((c['t'] if len(c['t'])<150 else '…'+' '.join(c['t'].split()[max(0,i-7):i+7])+'…',s,c['t']))
top=0
for k in sorted(gr):
    for p,v in sorted(gr[k].items()):
        top+=len(v); print(f'\n## {k} [{p}] {len(v)}'); [print('  -',a) for a,_,_ in v[:60]]
print('toplam',top)
json.dump(gr,open('/tmp/es.json','w'),ensure_ascii=False)
