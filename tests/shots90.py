import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for (w,h,n) in [(1024,1366,'ipad'),(390,844,'tel')]:
            pg=await b.new_page(viewport={"width":w,"height":h})
            await pg.goto("http://localhost:8789/index.html"); await pg.wait_for_timeout(1500)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const L=cls().students; L.forEach((s,i)=>{s.equipe=['Bleus','Rouges','Verts'][i%3]}); setStat(L[0],'abs'); setStat(L[1],'inap'); L[1].resp=['bleus']; W_().list=[]; persist();")
            for v,sb in [('prep','prog'),('prep','warm'),('prep','eleves'),('prep','courses'),('projet','contrats')]:
                await pg.evaluate(f"go('{v}','{sb}')")
                if sb=='warm': await pg.evaluate("document.querySelector('[data-action=\"wSug\"]').click()")
                if sb=='prog': await pg.evaluate("ui.pgAdd={i:0,cat:'jeu'}; render()")
                await pg.wait_for_timeout(300); await pg.screenshot(path=f"/tmp/sh85/{n}-{sb}.png")
            await pg.evaluate("download('fiche.pdf', new Blob(['%PDF-1.4'],{type:'application/pdf'}))"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"/tmp/sh85/{n}-pdf.png"); await pg.close()
        await b.close()
asyncio.run(main())
