"""Tekrar, kapı sınavı, seviye testi, lunapark, düello kaybı, yedek, günlük denemesi (bot kipinde)."""
import asyncio,sys,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--mute-audio']); c=await br.new_context(viewport={'width':390,'height':800},service_workers='block'); s=await c.new_page(); H=[]
        s.on('pageerror',lambda e:H.append('SAYFA '+str(e)[:300])); s.on('console',lambda m:H.append('KONSOL '+m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await s.goto('http://127.0.0.1:8802/#bot'); await s.wait_for_timeout(500)
        async def kos(ad,js,kont,sure=90,hata=0):
            await s.evaluate(f"window.HATA={hata};window.SONHATA=null;S.hik=1;"+js); t=time.time()
            while time.time()-t<sure:
                await s.wait_for_timeout(150)
                if await s.evaluate("!har.hidden||!!window.SONHATA"): break
            r=await s.evaluate(kont); h=await s.evaluate("window.SONHATA?String(window.SONHATA.stack||window.SONHATA).slice(0,400):''"); print(ad,'|',r,'|',round(time.time()-t,1),'sn',h); 
        dolu="for(let i=0;i<14;i++){for(let j=0;j<40;j++)S.w[i+'.'+j]=[1+(j%5),bugun()-1];S.g[i+'.0']=[1,bugun()-1,5,10];S.s[i]={k1:3,d1:3,k2:3,d2:3,k3:3,s:3,k4:3,o:3,y:3,p:3}};"
        await kos('tekrar',dolu+"oynat(tekrar)","[S.ktr===bugun(),vakti(S.w).length,vakti(S.g).length]")
        await kos('sınav A1 doğru',"oynat(()=>sinav(0))","JSON.stringify([S.kp,konum()])",120)
        await kos('sınav B2 hatalı',"oynat(()=>sinav(3))","JSON.stringify([S.kp])",120,.5)
        await kos('sınav B2 doğru',"oynat(()=>sinav(3))","JSON.stringify([S.kp, $('#sayfa').innerText.slice(0,60)])",120)
        await s.evaluate("kapatS()")
        for t in('kosu','ucan','bagla'): await kos('park '+t,f"oynat(()=>parkOyna('{t}'))","JSON.stringify(S.rek)",100,.25 if t!='bagla' else 0)
        await kos('pekiştir',"oynat(()=>pekistir('3.1'))","JSON.stringify(S.g['3.1'])",60,.2)
        await kos('seviye hep doğru',"S.atla=0;oynat(seviyeTesti)","S.atla",60)
        await kos('seviye hep yanlış',"S.atla=0;oynat(seviyeTesti)","S.atla",60,1)
        await kos('düello kayıp sonra kazanç',"setTimeout(()=>window.HATA=0,3500);oynat(()=>durakOyna(20,'p'))","JSON.stringify(S.s[20])",90,1)
        print('yedek',await s.evaluate("(async()=>{const k=await yedekAl(),a=JSON.stringify(S);S=JSON.parse(JSON.stringify(BOS));await yedekVer(k);return [k.length,JSON.stringify(S)===a]})()"))
        print('karşılaştırma',await s.evaluate("""[ayni("I've been","I have been"),ayni("she's gone","she has gone"),ayni("can't","cannot"),ayni("He's happy.","he is happy"),ayni("I'd go","I would go"),ayni("go","goes"),ayni("Don’t go!","do not go")]"""))
        for f in('sehirAc(3)','pasaport()','dolap()','ayarlar()','tekrarAc()','park()','belge()'): await s.evaluate(f); await s.wait_for_timeout(250); await s.screenshot(path='/tmp/s_'+f.split('(')[0]+'.png')
        print('hatalar',H[:10]); await br.close()
asyncio.run(main())
