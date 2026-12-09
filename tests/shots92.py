import asyncio, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8792"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; miss=[]
        for (w,h,n) in [(1024,1366,'ipad'),(390,844,'tel')]:
            pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
            pg.on("response",lambda r: miss.append(r.url) if r.status>=400 and '/img/' in r.url else None)
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const L=cls().students; L.forEach((s,i)=>{s.equipe=['Bleus','Rouges','Verts'][i%3]}); setStat(L[1],'inap'); L[1].resp=['bleus']; W_().list=[]; const c=S.settings.courses.find(x=>!x.bac&&x.type!=='dist'); S.currentCourseId=c.id; c.bal=true; c.balT=60; persist();")
            for v,sb in [('prep','prog'),('prep','warm'),('prep','eleves'),('prep','courses'),('projet','contrats')]:
                await pg.evaluate(f"go('{v}','{sb}'); scrollTo(0,0)")
                await pg.wait_for_timeout(500)
                if sb=='courses': await pg.evaluate("document.querySelector('.pg-illu') && document.querySelector('.pg-illu').scrollIntoView()")
                if sb=='eleves': await pg.evaluate("document.querySelector('.pres-box').scrollIntoView()")
                await pg.wait_for_timeout(300); await pg.screenshot(path=f"/tmp/sh85/i-{n}-{sb}.png")
            await pg.evaluate("S.role='eleve'; S.cnSid=cls().students[1].id; persist(); go('carnet')"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/tmp/sh85/i-{n}-inap.png")
            await pg.evaluate("go('pWarm')"); await pg.wait_for_timeout(500); await pg.screenshot(path=f"/tmp/sh85/i-{n}-pwarm.png")
            await pg.close()
        print('erreurs',errs,'images manquantes',miss); await b.close()
asyncio.run(main())
