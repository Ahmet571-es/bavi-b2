"""Oyunu gerçek düğmelerle baştan sona oynatan bot. python3 arac/bot.py <ilk> <son> [hata oranı] [g] [y]"""
import asyncio,sys,json,time
from playwright.async_api import async_playwright
a,b=int(sys.argv[1]),int(sys.argv[2]); hata=float(sys.argv[3]) if len(sys.argv)>3 else 0; g=int(sys.argv[4]) if len(sys.argv)>4 else 390; y=int(sys.argv[5]) if len(sys.argv)>5 else 800
TAS="""()=>{const r=[];const W=innerWidth;document.querySelectorAll('#alan *,#bant *,#sayfa *').forEach(e=>{if(e.closest('svg')||e.closest('.hava')||e.closest('.kosu')||e.closest('.cekme')||e.closest('.tirman')||e.closest('.deniz')||e.closest('.bant2')||e.closest('.ray')||e.closest('.fon')||e.closest('.kr')||e.closest('.sah'))return;const q=e.getBoundingClientRect();if(q.width&&(q.right>W+1.5||q.left<-1.5))r.push((e.className.baseVal||e.className||e.tagName)+':'+(e.textContent||'').replace(/\\s+/g,' ').slice(0,40));if((e.classList.contains('s')||e.classList.contains('bon')||e.classList.contains('dgm'))&&e.scrollWidth>e.clientWidth+2)r.push('IC '+e.textContent.replace(/\\s+/g,' ').slice(0,40))});return r.slice(0,4)}"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--mute-audio']); c=await br.new_context(viewport={'width':g,'height':y},service_workers='block'); s=await c.new_page(); H=[]
        s.on('pageerror',lambda e:H.append('SAYFA '+str(e)[:200])); s.on('console',lambda m:H.append('KONSOL '+m.text[:200]) if m.type=='error' and '404' not in m.text else None)
        await s.goto('http://127.0.0.1:'+__import__('os').environ.get('PORT','8802')+'/#bot'); await s.wait_for_timeout(500); await s.evaluate(f"window.HATA={hata};S.hik=1;S.atla=0"); T=set()
        for i in range(a,b+1):
            for d in (await s.evaluate(f'durakl({i})') if len(sys.argv)<=6 else sys.argv[6].split(',')):
                t=time.time(); await s.evaluate("([i,d])=>{window.BITTI=0;const x=S.s[i]&&S.s[i][d];S.ktr=bugun();oynat(async()=>{await durakOyna(i,d)})}",[i,d]); son=0
                while time.time()-t<120:
                    await s.wait_for_timeout(120)
                    r=await s.evaluate("([i,d])=>[!har.hidden,!!(S.s[i]&&S.s[i][d]),window.SONHATA?String(window.SONHATA&&window.SONHATA.stack||window.SONHATA).slice(0,300):'']",[i,d])
                    for q in await s.evaluate(TAS): T.add(f'{i}.{d} {q}')
                    if r[2]: H.append(f'{i}.{d} '+r[2]); await s.evaluate("window.SONHATA=null"); break
                    if r[0]: break
                if not r[1]: H.append(f'{i}.{d} BİTMEDİ harita={r[0]}: '+(await s.evaluate("alan.innerText.slice(0,200)")).replace('\n',' | '))
            print(i,'tamam',json.dumps(await s.evaluate(f"S.s[{i}]")),flush=True)
        print('kelime',await s.evaluate('ogrenilen()'),'düğüm',await s.evaluate('Object.keys(S.g).length'),'hata',len(H),'taşma',len(T)); [print(' H',h) for h in H[:20]]; [print(' T',t) for t in sorted(T)[:30]]
        await br.close()
asyncio.run(main())
