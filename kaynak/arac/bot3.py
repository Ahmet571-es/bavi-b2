"""Yeni parçalar: günün yarışı (her kural), lig haftası, sınav salonu (altı deneme, dört kâğıt), kapılar 3–5, kapışmalar 3–5, seviye testi, eski kayıt."""
import asyncio,json,sys,time
from playwright.async_api import async_playwright
G,Y=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,800)
TAS=open(__file__.replace('bot3','bot'),encoding='utf8').read().split('TAS="""')[1].split('"""')[0].replace('\\\\','\\')
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--mute-audio']); c=await br.new_context(viewport={'width':G,'height':Y},service_workers='block'); s=await c.new_page(); H=[]; T=set()
        s.on('pageerror',lambda e:H.append('SAYFA '+str(e)[:300])); s.on('console',lambda m:H.append('KONSOL '+m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await s.goto('http://127.0.0.1:'+__import__('os').environ.get('PORT','8802')+'/#bot'); await s.wait_for_timeout(500)
        async def kos(ad,js,kont,sure=120,hata=0):
            await s.evaluate(f"window.HATA={hata};window.SONHATA=null;S.hik=1;kapatS();"+js); t=time.time()
            await s.wait_for_timeout(200)
            while time.time()-t<sure:
                await s.wait_for_timeout(150)
                for q in await s.evaluate(TAS): T.add(f'{ad} {q}')
                if await s.evaluate("!har.hidden||!!window.SONHATA"): break
            else: H.append(ad+' BİTMEDİ '+(await s.evaluate("alan.innerText.slice(0,200)")).replace('\n',' | '))
            h=await s.evaluate("window.SONHATA?String(window.SONHATA.stack||window.SONHATA).slice(0,400):''"); print(ad,'|',await s.evaluate(kont),'|',round(time.time()-t,1),'sn',h,flush=True)
            if h: H.append(ad+' '+h)
        dolu="for(let i=0;i<100;i++){for(let j=0;j<40;j+=5)S.w[i+'.'+j]=[1+(j%5),bugun()-1];S.g[i+'.0']=[1,bugun()-1,5,10];S.s[i]={k1:3,d1:3,k2:3,d2:3,k3:3,s:3,k4:3,o:3,y:3,p:3}};S.kp={0:36,1:36,2:36,3:36};"
        await s.evaluate(dolu); print('konum',await s.evaluate('JSON.stringify(konum())'))
        for k in range(8): await kos(f'yarış {k}',f"S.yr=null;gunKuralK={k};KURAL.unshift(KURAL.splice({k},1)[0]);window.__b=(window.__b||0)+1;oynat(yarisOyna)","JSON.stringify([S.yr.e,S.yr.h,S.lig])",40,.2)
        print('lig haftası',await s.evaluate("(()=>{const r=[];for(let i=0;i<9;i++){S.lig.h-=1;S.lig.p=[3000,0,10,400,3000,3000,3000,3000,3000][i];S.lig.gs=4;haftaBak();const L=S.lig.son;r.push(L&&[L.l,L.sira,L.y,L.od]);delete S.lig.son}return JSON.stringify([r,S.lig])})()"))
        await s.evaluate("kapatS();yarisSayfa()"); await s.wait_for_timeout(300); await s.screenshot(path=f'/tmp/y_lig{G}.png'); await s.evaluate("kapatS()")
        for z in range(1,7):
            for k in('oku','din','yaz','kon'): await kos(f'deneme {z} {k}',f"oynat(()=>kagitOyna({z},'{k}'))",f"JSON.stringify([S.den[{z}]&&S.den[{z}].p.{k}])",120,.2)
            await s.evaluate(f"denemeAc({z})"); await s.wait_for_timeout(300); await s.screenshot(path=f'/tmp/y_den{z}_{G}.png'); await s.evaluate("kapatS()")
        print('karne',await s.evaluate("JSON.stringify(karne(1))")); await s.evaluate("sinavSalonu()"); await s.wait_for_timeout(300); await s.screenshot(path=f'/tmp/y_salon{G}.png'); await s.evaluate("kapatS()")
        for z in(1,): await kos('inceleme',f"window.BOTI=1;oynat(()=>incele({z},'oku'))","1",60); 
        await kos('inceleme din',"oynat(()=>incele(1,'din'))","1",60)
        for b in(3,4,5): await kos(f'kapı {b}',f"S.kp={{}};oynat(()=>sinav({b}))","JSON.stringify(S.kp)",150)
        for b in(3,4,5): await kos(f'kapışma {b}',f"S.bs={{}};oynat(()=>patron({b}))","JSON.stringify(S.bs)",200,.1)
        await kos('seviye hep doğru',"S.atla=0;S.s={};S.kp={};oynat(seviyeTesti)","JSON.stringify([S.atla,konum()])",90)
        await kos('seviye yarısı yanlış',"S.atla=0;oynat(seviyeTesti)","S.atla",90,.5)
        # eski sürüm kaydı: 84 şehrin hepsi bitmiş, dört kapı geçilmiş
        eski=json.dumps({"v":1,"w":{"0.0":[5,99999],"83.3":[2,1]},"g":{"0.0":[3,99999,5,10]},"s":{str(i):{k:3 for k in('k1','d1','k2','d2','k3','s','k4','o','y','p')} for i in range(84)},"kp":{"0":36,"1":35,"2":33,"3":34},"atla":0,"para":345,"sapka":"","gozluk":"","renk":"","mal":["s1"],"gun":3,"seri":3,"enseri":5,"ses":True,"sure":True,"mikrofon":True,"yazi":1,"hik":1,"ad":"Deneme","gv":None,"ktr":0,"not":{},"rek":{},"say":{"dogru":900,"soru":1000,"dk":200},"son":0,"konus":0,"gorulen":0})
        c2=await br.new_context(viewport={'width':G,'height':Y},service_workers='block'); s=await c2.new_page(); s.on('pageerror',lambda e:H.append('ESKİ '+str(e)[:300]))
        await s.add_init_script("if(!sessionStorage.ek){sessionStorage.ek=1;localStorage.setItem('bavi-b2-1',"+json.dumps(eski)+")}"); await s.goto('http://127.0.0.1:8802/'); await s.wait_for_timeout(1000)
        print('eski kayıt',await s.evaluate("JSON.stringify([konum(),S.para,S.kp,S.ad,S.lig,S.den])")); await s.screenshot(path=f'/tmp/y_eski{G}.png')
        for f in('pasaport()','sehirAc(84)','sehirAc(86)','yarisSayfa()','sinavSalonu()','belge()','park()','dolap()'):
            await s.evaluate(f); await s.wait_for_timeout(350); await s.screenshot(path='/tmp/y_e_'+f.replace('(','').replace(')','')+f'{G}.png'); 
            for q in await s.evaluate(TAS): T.add(f+' '+q)
            await s.evaluate("kapatS()")
        print('hata',len(H)); [print(' H',h) for h in H[:20]]; print('taşma',len(T)); [print(' T',t) for t in sorted(T)[:30]]; await br.close()
asyncio.run(main())
