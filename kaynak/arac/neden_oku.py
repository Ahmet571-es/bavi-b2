"""Yazılmış açıklamaları cümlesinin yanında gösterir: python3 neden_oku.py N …"""
import sys,re; sys.path.insert(0,'/home/claude/b2/arac'); from neden_bak import J
for n in map(int,sys.argv[1:]):
    c,g,b,f,m=J('c',n),J('g',n),J('b',n),J('f',n),J('m',n); print(f'\n=== {n}. ŞEHİR: '+' / '.join(f"{d['ad']}" for d in c['dugum']))
    print('KUR'); [print(f' {k}',g['ders'][int(k[0])][int(k[2:])][1],'→',g['ders'][int(k[0])][int(k[2:])][2],'| fazladan:',', '.join(g['ders'][int(k[0])][int(k[2:])][3]),'\n     NEDEN:',s) for k,s in f['kur'].items()]
    for z in(0,1):
        q=g['bosluk'][z]; P=re.split(r'(?<=[.!?”"])\s+',q['t']); print('BOSLUK',z)
        for i,(x,s) in enumerate(zip(q['b'],f['bosluk'][z])):
            cu=next((p for p in P if '{%d}'%(i+1) in p),''); print(f'  {i+1}:',re.sub(r'\{(\d)\}',lambda k:f'[{x[0]}]' if int(k[1])==i+1 else q['b'][int(k[1])-1][0],cu),'| yanlışlar:',' / '.join(x[1:]),'\n     NEDEN:',s)
    if f['cikan']:
        U=b['uzun']; print('CIKAN')
        for (p,s,*_),r in zip(U['cikan'],f['cikan']): t=U['p'][p][0]; k=t.index(s); print(f'  …{t[max(0,k-160):k]}【{s}】{t[k+len(s):k+len(s)+130]}…\n     NEDEN:',r)
    print('DON')
    for k,s in f['don'].items(): x=(c['dugum'][int(k[0])]['don']+g['don'][int(k[0])])[int(k[2:])]; print(f' {k}',x[0],'→',x[1],'|',x[2],'\n     NEDEN:',s)
    if f.get('alt'): print('ALT (oyunun ayrıca doğru sayacağı cümleler)')
    for k,L in f.get('alt',{}).items():
        if k[0]=='g': a=g['ders'][int(k[1])][int(k[3:])]; tr,h=a[1],a[2]
        else: x=(c['dugum'][int(k[0])]['madde']+g['madde'][int(k[0])])[int(k[2:])]; tr,h=x[1],x[0]
        print(f' {k}',tr,'→',h,' ＋ ',' ＋ '.join(L))
    if f.get('trm'): print('TRM')
    for k,s in f.get('trm',{}).items(): a=k.split('.'); q=m['s'][int(a[0])]; print(f' {k}',q[2][int(a[1])][0] if len(a)>1 else q[1],'=',s)
