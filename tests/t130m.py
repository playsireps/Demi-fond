import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]
        for w,h in [(390,844),(768,1024)]:
            pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1200)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
            for t in ["eleves","carnet"]:
                await pg.evaluate(f"ui.ckTab='{t}'; go('home')"); await pg.wait_for_timeout(300)
                ov=await pg.evaluate("[document.documentElement.scrollWidth>innerWidth+1, [...document.querySelectorAll('.cockpit .tab')].map(x=>x.getBoundingClientRect().right>innerWidth+1).some(Boolean)]")
                print(w,t,'débordement page/onglets',ov)
                await pg.screenshot(path=f"/tmp/t130m_{w}_{t}.png")
            await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(300)
            print(w,'console', await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"))
        print('erreurs',errs); await b.close()
asyncio.run(main())
