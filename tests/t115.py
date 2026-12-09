import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1100}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('home')"); await pg.wait_for_timeout(300)
        print(await pg.evaluate("[...document.querySelectorAll('.ck-ctx .it .l')].map(e=>e.innerText)"))
        print(await pg.evaluate("document.querySelector('.ck-cond').innerText"), await pg.evaluate("/Piste \\d+ m · plots/.test(document.querySelector('.ck-list').innerText)"))
        await pg.screenshot(path="/tmp/home115.png")
        await pg.click('.ck-cond button'); await pg.wait_for_timeout(200); print(await pg.evaluate("ui.view+'/'+ui.sub"))
        await pg.evaluate("go('projet','contrats')"); await pg.wait_for_timeout(300); await pg.screenshot(path="/tmp/ct115.png")
        print(errs); await b.close()
asyncio.run(main())
