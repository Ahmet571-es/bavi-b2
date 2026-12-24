"""ses/mp3/<id>.mp3 kliplerini şehir paketlerine dizer: ses/k{i}.bin, ses/d{i}.bin, ses/e{i}.bin (sürüm 2) ve ses/ix{i}.json. ix.e: klip adı -> sıra, ix.el: uzunluklar"""
import json,os
S='/home/claude/b2/ses/'; ek=[]; top={'k':0,'d':0,'e':0}
for i in range(84):
    o=json.load(open(S+f'sira{i}.json')); ix={}
    for t in 'kde':
        q=o.get(t,[]); A=list(q.items()) if t=='e' else [(None,c) for c in q]; b=[];L=[];ad={};var={}
        for a,c in A:
            if t=='e' and c in var: ad[a]=var[c]; continue
            f=S+f'mp3/{c}.mp3'
            if not os.path.exists(f): ek.append((i,t,a or c)); x=b''
            else: x=open(f,'rb').read()
            if a: ad[a]=len(L); var[c]=len(L)
            L.append(len(x)); b.append(x)
        b=b''.join(b); open(S+f'{t}{i}.bin','wb').write(b); top[t]+=len(b)
        if t=='e': ix['e']=ad; ix['el']=L
        else: ix[t]=L
    json.dump(ix,open(S+f'ix{i}.json','w'))
print('eksik',len(ek),ek[:5],'toplam MB',{a:round(b/1e6,1) for a,b in top.items()})
