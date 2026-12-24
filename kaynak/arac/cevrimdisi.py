"""İnternetsiz çalışma, sürüm geçişi ve kayıt denemesi (gerçek service worker ile)."""
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport={'width':390,'height':800}); s=await c.new_page(); H=[]; s.on('pageerror',lambda e:H.append(str(e)[:200]))
        await s.goto('http://127.0.0.1:8802/'); await s.wait_for_timeout(2500)
        await s.evaluate("S.hik=1;S.s[0]={k1:3};S.w['0.0']=[1,1];kaydet();$('#hikaye').hidden=true;ayarlar()"); await s.evaluate("indir(0,document.querySelector('[data-i=\"0\"]',$('#sayfa')))")
        for _ in range(120):
            await s.wait_for_timeout(500); t=await s.evaluate("$('#i0')&&$('#i0').textContent")
            if t and ('İndi' in t or 'inemedi' in t): break
        print('indirme:',t); await c.set_offline(True); await s.reload(); await s.wait_for_timeout(1500)
        print('çevrimdışı açılış:',await s.evaluate("[document.title,ogrenilen(),SEHIR.length,!har.hidden,document.fonts.check('800 20px Baloo')]"))
        print('çevrimdışı ses:',await s.evaluate("(async()=>{ac();const r=[];for(const a of['3.w0','3.c39','5.m0.4','7.s2','9.o0','13.t1.2','0.x0.0','0.g0.0.0','5.v3','9.n0','2.z1','11.rb0','4.t0.4']){try{const b=await sesAl(a);r.push(a+' '+b.duration.toFixed(1))}catch(e){r.push(a+' HATA '+e)}}return r})()"))
        print('çevrimdışı indirilmemiş şehir:',await s.evaluate("sehir(40).then(()=>'açıldı',e=>'beklenen hata '+JSON.stringify(e))"))
        await s.evaluate("oynat(()=>durakOyna(2,'k1'))"); await s.wait_for_timeout(1200); print('durak:',(await s.evaluate("alan.innerText.slice(0,80)")).replace('\n',' | ')); await s.screenshot(path='/tmp/cev.png'); print('hatalar',H); await b.close()
asyncio.run(main())
