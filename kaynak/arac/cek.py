# ekran goruntusu: python3 arac/cek.py <ad> <js> [g y] [bekle ms]
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    ad,js=sys.argv[1],sys.argv[2]; g,y=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (390,800); ms=int(sys.argv[5]) if len(sys.argv)>5 else 900
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport={'width':g,'height':y},device_scale_factor=1.5,service_workers='block'); s=await c.new_page()
        s.on('pageerror',lambda e:print('HATA',e)); s.on('console',lambda m:print('konsol',m.text) if m.type=='error' else None)
        await s.goto('http://127.0.0.1:8802/'); await s.wait_for_timeout(700)
        if js.strip():
            for i,j in enumerate(js.split('@@')):
                j=j.strip()
                if j.startswith('sc:'): await s.wait_for_timeout(int(j[3:] or 300)); await s.screenshot(path=f'/tmp/{ad}{i}.png'); continue
                if j.startswith('w:'): await s.wait_for_timeout(int(j[2:])); continue
                try: r=await s.evaluate(j if j.startswith('(') else '()=>{'+j+'}'); 
                except Exception as e: print('js',str(e)[:300]); r=None
                if r is not None: print(r)
        await s.wait_for_timeout(ms); await s.screenshot(path=f'/tmp/{ad}.png'); await b.close()
asyncio.run(main())
