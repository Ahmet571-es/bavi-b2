"""Üçüncü sürüm (85–144) için şehir kartı: python3 plan3.py N [N …] — tema, düğümler, 40 kelime, türler, hikâye satırı"""
import sys,json,re,os
B='/home/claude/b2/'; sys.path.insert(0,B+'arac')
from mufredat import hepsi
H=hepsi()
DIN=['radio interview (host + guest)','audio guide in a museum or old house (one voice)','short university-style talk for beginners (one voice)','a true story told on stage (one voice)','work meeting recording (two voices)','documentary narration (one voice)','news feature with a reporter and a witness (two voices)','long voice message to a friend (one voice)','help-line call with a real problem (two voices)','conference talk with a surprising idea (one voice)','audio diary over several days (one voice)','expert answers listeners\' letters (one voice)','live commentary from an unusual event (two voices)']
PAN=['podcast with three hosts who disagree','five short monologues by five people on one topic (no dialogue)','radio call-in show: host + three callers','panel discussion: moderator + three guests','family debate around a table (four people)','student seminar with a tutor (four people)','planning meeting of a small team (four people)','town-hall meeting (four people)','book, film or game club (four people)','five short monologues: five witnesses of the same event','quiz-show team thinking aloud (three people)']
UZ=['magazine article','short story with a twist','interview (question and answer, printed)','popular science explained','opinion column with humor','life of an invented person','travel piece','letters or diary pages','"I tried it for a month" report','behind-the-scenes report','essay about a small everyday thing','a mystery and its (real or plausible) solution']
ES=['four answers in an online forum','four reviews of the same place, book or product','four short portraits of people with one job','four diary extracts','four course or volunteer project descriptions','four experts\' short opinions','four memories of the same day','four city or place descriptions','four letters to the editor']
YAZ=['opinion essay','informal email','article for a magazine','report','review','formal email (request, complaint or application)','for-and-against essay','story','proposal','speech or toast']
KISA=['message','short review','diary entry','short description','reply to a comment','short instructions','short biography','note of apology or thanks']
ODA=[87+3*i for i in range(20)]
def tur(n):
    k=n-85; return dict(dinleme=DIN[k%13],panel=PAN[(k*3+1)%11],uzun=UZ[(k*5+2)%12],esle=ES[(k*2+3)%9],uzunyazi=YAZ[(k*3)%10],yazma=KISA[(k*3+2)%8])
if __name__=='__main__':
    W={}
    for f in('sehirler','yeni3'):
        if os.path.exists(B+f'dagitim/{f}.json'): W.update(json.load(open(B+f'dagitim/{f}.json')))
    P=open(B+'dagitim/macera_plan3.md',encoding='utf8').read()
    for n in map(int,sys.argv[1:]):
        x=H[n-1]; w=W.get(str(n),[]); t=tur(n)
        print(f"\n=== CITY {n}  {x['en']} (Turkish: {x['ad']})  B2, region {'B2.2' if n<115 else 'B2.3'}{'  — LOCKED ROOM city' if n in ODA else ''}\ntheme: {x['tema']} ({x['ipucu']})\nknot 1: {x['k1']}\nknot 2: {x['k2']}")
        for i in range(4): print(f"pack {i+1}: "+', '.join(w[i*10:i*10+10]))
        print('genres — listening:',t['dinleme'],'| panel:',t['panel'],'| long reading:',t['uzun'],'| matching texts:',t['esle'],'| long writing:',t['uzunyazi'],'| short writing (file c):',t['yazma'])
        m=re.search(rf'^{n} .*$',P,re.M); print('story:',m[0] if m else '')
