"""ses-cikti dalındaki klipleri ses/mp3'e alır, raporu biriktirir ve şüphelileri yazar."""
import subprocess,json,os,re,glob,shutil
U='/home/claude/b2/uretim'; S='/home/claude/b2/ses/'; os.makedirs(S+'mp3',exist_ok=True); g=lambda *a:subprocess.run(['git','-C',U,*a],check=True,capture_output=True).stdout
g('fetch','-q','--depth','1','origin','ses-cikti'); shutil.rmtree('/tmp/sc',ignore_errors=True); os.makedirs('/tmp/sc'); p=subprocess.Popen(['git','-C',U,'archive','FETCH_HEAD'],stdout=subprocess.PIPE); subprocess.run(['tar','x','-C','/tmp/sc'],stdin=p.stdout,check=True)
n=0
for f in glob.glob('/tmp/sc/ses/*.mp3'): shutil.copy(f,S+'mp3/'); n+=1
R={}
if os.path.exists(S+'rapor.json'): R=json.load(open(S+'rapor.json'))
for l in open('/tmp/sc/rapor.jsonl',encoding='utf8'): r=json.loads(l); R[r['id']]=r
json.dump(R,open(S+'rapor.json','w'),ensure_ascii=False); print('alınan klip',n,'toplam rapor',len(R),'süre saat',round(sum(r['s'] for r in R.values())/3600,2))
