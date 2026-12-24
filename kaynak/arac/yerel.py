import sys,json,re,numpy as np,os
sys.argv=['x','0','1']
S=open('/home/claude/b2/uretim/uret.py').read()
os.chdir('/home/claude/work/tts')
S=S.split("R=open(f'cikti")[0]
S=re.sub(r"L=\[json.*?\]\[p::N\];","L=[];",S)
S=re.sub(r"^W=.*$","",S,flags=re.M).replace("; W=glob.glob('sherpa-onnx-whisper*')[0]+'/'","")
S=re.sub(r"^WH=.*$","",S,flags=re.M); S=S.replace("os.makedirs('cikti',exist_ok=True)","pass")
exec(S)
def soyle(f,v='af_heart',h=.88,kirp=True):
    x,sr=k.create(f,voice=v,speed=h,is_phonemes=True); x=np.asarray(x,dtype=np.float32); y=trim(x,sr) if kirp else x; return y*.89/np.max(np.abs(y)),sr,x
