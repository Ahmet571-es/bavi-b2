"""Uygulama simgeleri ve WhatsApp kapağı"""
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
S='/home/claude/b2/site/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport={'width':1200,'height':630}); await g.goto('http://127.0.0.1:8802/#bot'); await g.wait_for_timeout(500)
        for ad,boy,r,ol in(('icon-512',512,112,.86),('icon-maske',512,0,.66),('apple-touch-icon',180,0,.8),('icon-192',192,42,.86)):
            await g.set_viewport_size({'width':boy,'height':boy})
            await g.evaluate(f"document.body.innerHTML='<div class=\"kumas b2\" style=\"position:fixed;inset:0;border-radius:{r}px;display:grid;place-items:center;overflow:hidden\"><div style=\"width:{boy*ol}px;margin-top:{boy*.03}px\">'+dolasik()+'</div></div>';document.body.className='';document.body.style.background='transparent';document.documentElement.style.background='transparent'")
            await g.screenshot(path=S+ad+'.png',omit_background=True)
            im=Image.open(S+ad+'.png'); im=im.convert('RGBA') if r else im.convert('RGB'); im=im.quantize(200,method=Image.FASTOCTREE) if r else im.quantize(200); im.save(S+ad+'.png')
        await g.set_viewport_size({'width':1200,'height':630})
        await g.evaluate("""document.body.innerHTML='<div class="kumas b1" style="position:fixed;inset:0;overflow:hidden"><div style="position:absolute;left:0;right:0;bottom:0;height:74px">'+kilim('#0c7f71','#ff4f8b','#fff')+'</div><h1 style="position:absolute;left:66px;top:70px;font-size:118px;line-height:.9">Bavi ve<br>Dolaşık</h1><p style="position:absolute;left:70px;top:312px;font:800 43px/1.18 Baloo;width:560px">Sıfırdan B2\\'ye<br>İngilizce oyunu</p><p style="position:absolute;left:70px;top:436px;font-size:27px;width:500px">288 ders, 7.380 kelime, 144 bölümlük hikâye. Ücretsiz, üyelik yok.</p><div style="position:absolute;right:44px;top:44px;width:430px">'+dolasik()+'</div><div style="position:absolute;right:392px;bottom:34px;width:216px">'+bavi('uz')+'</div></div>'""")
        await g.wait_for_timeout(300); await g.screenshot(path='/tmp/kapak.png'); Image.open('/tmp/kapak.png').convert('RGB').save(S+'kapak.jpg',quality=86,optimize=True); await b.close()
asyncio.run(main())
