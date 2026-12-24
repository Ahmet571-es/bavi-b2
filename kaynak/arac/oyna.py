"""Elle oynama aracı. python3 oyna.py PORT ac [sifirla]  → tarayıcıyı açar (390x800, telefon); sonraki çağrılar aynı oyunu sürdürür.
python3 oyna.py PORT KOMUT…   komutlar sırayla: t:"metin" (o yazılı düğmeye dokun) | s:"css" (seçiciye dokun) | y:"metin" (kutuya yaz) | w:ms | js:"kod" | r:dosya.jpg (ekran görüntüsü) | m (ekrandaki yazı ve düğmeler)"""
import asyncio,subprocess,sys,time,urllib.request
from playwright.async_api import async_playwright
P=int(sys.argv[1]); K=sys.argv[2:]
async def main():
    async with async_playwright() as p:
        if K[0]=='ac':
            subprocess.Popen([p.chromium.executable_path,'--headless=new','--no-sandbox','--mute-audio','--autoplay-policy=no-user-gesture-required',f'--remote-debugging-port={P}',f'--user-data-dir=/tmp/oyna{P}','--window-size=390,800','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
            for _ in range(50):
                try: urllib.request.urlopen(f'http://127.0.0.1:{P}/json/version',timeout=1); break
                except Exception: time.sleep(.2)
        b=await p.chromium.connect_over_cdp(f'http://127.0.0.1:{P}'); c=b.contexts[0]; s=c.pages[0] if c.pages else await c.new_page(); s.set_default_timeout(5000)
        cd=await c.new_cdp_session(s); await cd.send('Emulation.setDeviceMetricsOverride',{'width':390,'height':800,'deviceScaleFactor':1,'mobile':True}); await cd.send('Emulation.setTouchEmulationEnabled',{'enabled':True})
        if K[0]=='ac':
            await s.goto('http://127.0.0.1:8802/'); 
            if 'sifirla' in K: await s.evaluate("window.onpagehide=null;localStorage.clear()"); 
            await s.wait_for_timeout(800)
        for k in ([] if K[0]=='ac' else K)+(['m'] if K[-1][:1] not in('m','r') else []):
            a,_,v=k.partition(':')
            try:
                if a=='t': 
                    L=s.locator('button:visible, .kr:visible, [onclick]:visible').filter(has_text=v); n=await L.count(); j=0
                    for i in range(n):
                        if (await L.nth(i).inner_text()).strip().split('\n')[0].strip()==v: j=i; break
                    if not n: print('DÜĞME YOK:',v); continue
                    await L.nth(j).click()
                elif a=='s': await s.locator(v).first.click()
                elif a=='y': await s.locator('input:visible, textarea:visible, [contenteditable]:visible').first.fill(v)
                elif a=='w': await s.wait_for_timeout(int(v))
                elif a=='js': print('js →',str(await s.evaluate(v))[:1500])
                elif a=='r': await s.screenshot(path=v,type='jpeg',quality=80); print('resim',v)
                elif a=='m': print(await s.evaluate("""()=>{const g=e=>{if(!e||e.hidden)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!='hidden'};const L=['hikaye','perde','sayfa','sahne'].map(i=>document.getElementById(i)).filter(g),f=L.find(e=>e.innerText.trim())||null;const kok=f||document.getElementById('alt').parentElement||document.body;return (f?'['+f.id+'] ':'[harita] ')+(f?f.innerText.replace(/\\n{2,}/g,'\\n').slice(0,1800):'')+'\\n--- düğmeler: '+[...kok.querySelectorAll('button')].filter(g).map(b=>(b.innerText.trim().replace(/\\n/g,' / ')||b.getAttribute('aria-label')||'#'+b.id||b.className)+(b.disabled?' (kapalı)':'')).slice(0,60).join(' | ')}"""))
                await s.wait_for_timeout(150)
            except Exception as e: print('OLMADI',k,str(e).split('\n')[0][:160])
asyncio.run(main())
