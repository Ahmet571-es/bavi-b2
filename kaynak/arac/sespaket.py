"""ses/mp3/<id>.mp3 kliplerini şehir paketlerine dizer: ses/k{i}.bin, ses/d{i}.bin, ses/ix{i}.json"""
import json,os
S='/home/claude/b2/ses/'; ek=[]; top=0
for i in range(84):
    o=json.load(open(S+f'sira{i}.json')); ix={}
    for t in 'kd':
        b=b'';L=[]
        for c in o[t]:
            f=S+f'mp3/{c}.mp3'
            if not os.path.exists(f): ek.append((i,t,c)); L.append(0); continue
            x=open(f,'rb').read(); b+=x; L.append(len(x))
        open(S+f'{t}{i}.bin','wb').write(b); ix[t]=L; top+=len(b)
    json.dump(ix,open(S+f'ix{i}.json','w'))
print('eksik',len(ek),ek[:5],'toplam MB',round(top/1e6,1))
