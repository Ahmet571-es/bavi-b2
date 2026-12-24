import sys,json
sys.path.insert(0,'/home/claude/b2/arac')
from mufredat import hepsi
H=hepsi(); W=json.load(open('/home/claude/b2/dagitim/sehirler.json'))
for a in sys.argv[1:]:
    n=int(a); x=H[n-1]; w=W[str(n)]
    print(f"=== ŞEHİR {n}  {x['ad']} / {x['en']}  seviye {x['lv']}\ntema: {x['tema']} ({x['ipucu']})\ndüğüm 1: {x['k1']}\ndüğüm 2: {x['k2']}")
    for i in range(4): print(f"paket {i+1}: "+', '.join(w[i*10:i*10+10]))
n=int(sys.argv[1])
print('\nDaha önce öğretilen dilbilgisi:'); print(' · '.join(y for x in H[:n-1] for y in(x['k1'],x['k2'])) or '(yok)')
