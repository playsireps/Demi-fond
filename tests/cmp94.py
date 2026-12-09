import asyncio
from playwright.async_api import async_playwright
import numpy as np
from PIL import Image
import io
async def shot(pg,port,setup):
    await pg.goto(f"http://localhost:{port}/index.html"); await pg.wait_for_timeout(1500)
    await pg.evaluate(setup); await pg.wait_for_timeout(500)
    await pg.evaluate("document.querySelectorAll('#signature,#app-version').forEach(e=>e.style.visibility='hidden')")
    return np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')).astype(int)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name,setup in [('eps',"closeModal();S.role='eleve';go('eps')"),('perso',"closeModal();S.role='eleve';go('perso')"),('boite',"closeModal();S.role='eleve';go('boite')"),('carnet',"closeModal();S.role='eleve';go('carnet')"),('cockpit',"closeModal();S.role='prof';ui.unlocked=true;go('home')"),('params',"closeModal();S.role='prof';ui.unlocked=true;go('params')"),('course',"closeModal();S.role='prof';ui.unlocked=true;go('course')")]:
            r=[]
            for port in (8788,8789):
                ctx=await b.new_context(viewport={"width":768,"height":1024}); pg=await ctx.new_page(); r.append(await shot(pg,port,setup)); await ctx.close()
            d=(np.abs(r[0]-r[1]).max(2)>30)
            ys=np.where(d.any(1))[0]
            print(name, 'pixels différents %.3f%%'%(100*d.mean()), ('lignes %d-%d'%(ys.min(),ys.max())) if len(ys) else '')
        await b.close()
asyncio.run(main())
