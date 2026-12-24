"""Ekran görüntüleri tek sayfada: python3 sahneler.py <çıktı.jpg> [g y] -- 'js1' 'js2' ... Her js ayrı sayfada çalışır, c = 1. şehir, cc = 60. şehir içeriği."""
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image
i=sys.argv.index('--'); on=sys.argv[1:i]; J=sys.argv[i+1:]; g,y=(int(on[1]),int(on[2])) if len(on)>2 else (390,800)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); R=[]
        for j in J:
            c=await b.new_context(viewport={'width':g,'height':y},service_workers='block'); s=await c.new_page(); s.on('pageerror',lambda e:print('HATA',e)); s.on('console',lambda m:print('konsol',m.text) if m.type=='error' and '404' not in m.text else None)
            await s.goto('http://127.0.0.1:8802/'); await s.wait_for_timeout(500); await s.evaluate("S.hik=1;document.querySelector('#hikaye').hidden=true;S.ses=false"); await s.evaluate("(async()=>{window.c=await sehir(0);window.cc=await sehir(59);await sozluk()})()")
            for q in j.split('@@'):
                q=q.strip()
                if q.startswith('w:'): await s.wait_for_timeout(int(q[2:])); continue
                if q=='sc': R.append(await s.screenshot()); continue
                try: await s.evaluate('()=>{'+q+'}')
                except Exception as e: print('js',str(e)[:300])
            await s.wait_for_timeout(700); R.append(await s.screenshot()); await c.close()
        await b.close(); a=[Image.open(io.BytesIO(r)).convert('RGB') for r in R]; im=Image.new('RGB',(g*len(a)+4*(len(a)-1),y),'#000'); [im.paste(q,((g+4)*k,0)) for k,q in enumerate(a)]; im.save(on[0],quality=85); print(len(a),im.size)
asyncio.run(main())
