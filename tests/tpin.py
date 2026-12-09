import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8784/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=false; go('home')"); await pg.wait_for_timeout(300)
        await pg.click('[data-action="switchRole"], [data-action="openProf"]'); await pg.wait_for_timeout(400)
        keys=await pg.evaluate("[...document.querySelectorAll('#modalRoot button')].map(b=>(b.dataset.action||'')+':'+(b.dataset.k||b.dataset.d||b.textContent.trim())).slice(0,14)")
        print(keys)
        for d in "0000":
            await pg.click(f'#modalRoot button:text-is("{d}")'); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(800)
        await pg.wait_for_timeout(600)
        await pg.click('#modalRoot button[aria-label="Plus tard"]'); await pg.wait_for_timeout(400)
        for w in [0,1000]:
            await pg.wait_for_timeout(w)
            print(json.dumps(await pg.evaluate("[S.role, ui.unlocked, ui.view, !!document.querySelector('#profNav:not([hidden])'), !!document.querySelector('.cockpit'), (document.querySelector('#main')||{}).innerText.slice(0,80), document.querySelectorAll('#modalRoot *').length]"),ensure_ascii=False), errs)
        await b.close()
asyncio.run(main())
