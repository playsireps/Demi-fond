import asyncio, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1]; TAG=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]
        for (w,h,n) in [(390,844,'tel'),(768,1024,'ipad'),(1024,768,'pay'),(1440,900,'pc')]:
            ctx=await b.new_context(viewport={"width":w,"height":h}); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1800)
            await pg.evaluate("closeModal(); S.role='eleve'; persist(); go('home')"); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"/tmp/sh85/{TAG}-{n}.png")
            if n=='tel': await pg.screenshot(path=f"/tmp/sh85/{TAG}-{n}-full.png",full_page=True)
            await ctx.close()
        print('erreurs',errs); await b.close()
asyncio.run(main())
