"""ses/mp3/<id>.mp3 kliplerini paketlere dizer: ses/k{i}.bin, d{i}.bin, e{i}.bin, q{i}.bin (85 ve sonrası: sohbet, oda) ve ses/ix{i}.json; denemeler: ses/t{z}.bin, ixt{z}.json"""
import json,os
S='/home/claude/b2/ses/'; ek=[]; top={}
def paket(t,i,A):
    b=[];L=[];ad={};var={}
    for a,c in A:
        if a and c in var: ad[a]=var[c]; continue
        f=S+f'mp3/{c}.mp3'
        if not os.path.exists(f): ek.append((i,t,a or c)); x=b''
        else: x=open(f,'rb').read()
        if a: ad[a]=len(L); var[c]=len(L)
        L.append(len(x)); b.append(x)
    b=b''.join(b); open(S+f'{t}{i}.bin','wb').write(b); top[t]=top.get(t,0)+len(b); return ad,L
for i in range(144):
    if not os.path.exists(S+f'sira{i}.json'): continue
    o=json.load(open(S+f'sira{i}.json')); ix={}
    for t in 'kd': ix[t]=paket(t,i,[(None,c) for c in o.get(t,[])])[1]
    ix['e'],ix['el']=paket('e',i,list(o.get('e',{}).items()))
    if o.get('q'): ix['q'],ix['ql']=paket('q',i,list(o['q'].items()))
    json.dump(ix,open(S+f'ix{i}.json','w'))
for z in range(1,7):
    if not os.path.exists(S+f'sirat{z}.json'): continue
    o=json.load(open(S+f'sirat{z}.json')); ix={}; ix['e'],ix['el']=paket('t',z,list(o['e'].items())); json.dump(ix,open(S+f'ixt{z}.json','w'))
print('eksik',len(ek),ek[:5],'toplam MB',{a:round(b/1e6,1) for a,b in top.items()})
