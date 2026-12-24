"""Ses üretimi (GitHub'ın sunucusunda çalışır). python uret.py <parça> <toplam>
liste.jsonl: her satır {"id","t" metin,"v" ses,"h" hız,"f" hazır fonem (varsa),"w" tek kelime mi}. Çıktı: cikti/<id>.mp3 ve cikti/rapor_<parça>.jsonl"""
import sys,json,os,re,subprocess,time,numpy as np
import onnxruntime as ort, sherpa_onnx, glob
from kokoro_onnx import Kokoro
from num2words import num2words
p,N=int(sys.argv[1]),int(sys.argv[2]); L=[json.loads(l) for l in open('liste.jsonl',encoding='utf8')][p::N]; os.makedirs('cikti',exist_ok=True)
so=ort.SessionOptions(); so.intra_op_num_threads=os.cpu_count()
k=Kokoro.from_session(ort.InferenceSession('kokoro-v1.0.onnx',so,providers=['CPUExecutionProvider']),'voices-v1.0.bin')
D=glob.glob('sherpa-onnx-nemo-parakeet*')[0]+'/'; W=glob.glob('sherpa-onnx-whisper*')[0]+'/'
PK=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',joiner=D+'joiner.int8.onnx',tokens=D+'tokens.txt',num_threads=os.cpu_count(),model_type='nemo_transducer')
WH=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=W+'small.en-encoder.int8.onnx',decoder=W+'small.en-decoder.int8.onnx',tokens=W+'small.en-tokens.txt',num_threads=os.cpu_count(),language='en',task='transcribe')
def trim(x,sr):
    """baştaki zayıf f/h/s ve sondaki ç/c/ş kesilmesin diye iki eşikli kırpma"""
    a=np.abs(x); i=np.where(a>.012)[0]
    if not len(i): return x
    j=np.where(a>.004)[0]; e=np.where(a>.006)[0]; b=max(j[0],i[0]-int(.14*sr)); s=min(e[-1],i[-1]+int(.12*sr))
    y=x[max(0,b-int(.03*sr)):min(len(x),s+int(.09*sr))].copy(); f=int(.006*sr); y[:f]*=np.linspace(0,1,f); g=int(.04*sr); y[-g:]*=np.linspace(1,0,g); return y
def asr(r,x,sr):
    z=np.zeros(int(.35*sr),np.float32); x=np.concatenate([z,x,z]).astype(np.float32); s=r.create_stream(); s.accept_waveform(sr,x); r.decode_stream(s); return s.result.text
KIS=[("can't",'can not'),('cannot','can not'),("won't",'will not'),("n't",' not'),("'re",' are'),("'ve",' have'),("'ll",' will'),("'m",' am')]
def nz(s):
    s=s.lower().replace('’',"'"); s=re.sub(r'(\d+):00',r'\1',s); s=re.sub(r'\$(\d+)',r'\1 dollars',s); s=re.sub(r'(\d+)%',r'\1 percent',s); s=re.sub(r'\b(\d+)(st|nd|rd|th)\b',lambda m:num2words(int(m[1]),to='ordinal'),s); s=re.sub(r'\d+',lambda m:' '+num2words(int(m[0]))+' ',s)
    for a,b in KIS: s=s.replace(a,b)
    s=re.sub(r"'(s|d)\b",r' \1',s); return re.sub(r'[^a-z]+','',s)
def uz(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        o,d[0]=d[0],i
        for j,y in enumerate(b,1): o,d[j]=d[j],min(d[j]+1,d[j-1]+1,o+(x!=y))
    return d[-1]
import cmudict; CD=cmudict.dict()
ps=lambda w:{re.sub(r'\d','',' '.join(p)) for p in CD.get(w,[])}
def tekuz(a,t):
    """tek kelime: eş sesli ve başa eklenen a/the sayılmaz"""
    t=t.lower()
    if nz(a)==nz(t): return 0
    a=re.sub(r"[^a-z' ]",'',a.lower()).strip()
    for x,c in ((a,0),(re.sub(r'^(a|an|the) ','',a),.5)):
        if x.replace(' ','')==t.replace(' ',''): return c
        if ' ' not in x and ' ' not in t and ps(x)&ps(t): return c
    return uz(nz(a),nz(t)) or 1
R=open(f'cikti/rapor_{p}.jsonl','w'); t0=time.time(); sn=0
for n,c in enumerate(L):
    en=None
    F=c['f']; DN=[(c['v'],c['h'],F),(c['v'],c['h']*.94,F),(c['v'],c['h']*1.05,F)]
    if c['w']: Z=F[:-1]; DN=[(c['v'],c['h'],F),(c['v'],.8,F),(c['v'],.88,f'“{Z}.”'),(c['v'],.88,f'—{Z}.'),(c['v'],.96,F),(c['v'],.88,Z+'!'),(c['v'],.8,f', {Z}.'),('af_bella',.88,F),('af_bella',.8,f'“{Z}.”'),('af_sarah',.88,F),('af_sarah',.8,Z+'!'),('am_michael',.88,F),('am_michael',.96,f'“{Z}.”')]
    for ses,hiz,fo in DN:
        x,sr=k.create(fo,voice=ses,speed=hiz,is_phonemes=True); x=trim(np.asarray(x,dtype=np.float32),sr); x*=.89/(np.max(np.abs(x)) or 1)
        h=nz(c['t']); a=asr(PK,x,sr); u=uz(nz(a),h); b=''
        if c['w']: u=tekuz(a,c['t'])
        if u>(0 if c['w'] else len(h)*.04): b=asr(WH,x,sr) if len(x)/sr<28 else ''; u2=(tekuz(b,c['t']) if c['w'] else uz(nz(b),h)) if b else 99; u=min(u,u2)
        if en is None or u<en[0]: en=(u,x,a,b,hiz,ses)
        if u<=len(h)*.04: break
    u,x,a,b,hiz,ses=en; sn+=len(x)/sr
    q=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ac','1','-c:a','libmp3lame','-b:a','32k','-write_xing','0','-id3v2_version','0',f"cikti/{c['id']}.mp3"],input=x.astype(np.float32).tobytes()); assert q.returncode==0
    R.write(json.dumps({'id':c['id'],'t':c['t'],'u':u,'n':len(nz(c['t'])),'a':a,'b':b,'s':round(len(x)/sr,2),'h':round(hiz,3),'v':ses},ensure_ascii=False)+'\n'); R.flush()
    if n%50==0: print(n,len(L),round(time.time()-t0),'sn, ses',round(sn),flush=True)
