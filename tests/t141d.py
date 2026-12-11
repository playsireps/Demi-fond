import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; pg=await b.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1000)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const k=cls(); k.races={}; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); const r=race(); r.chrono.status='paused'; r.chrono.acc=400; bumpBal(runners()[0].id,1,'br',1); persist()")
        n0=await pg.evaluate("(cls().history||[]).length")
        await pg.evaluate("archive()"); await pg.wait_for_timeout(500)
        print('historique', n0, '→', await pg.evaluate("(cls().history||[]).length"), await pg.evaluate("(document.querySelector('.toast')||{}).innerText"))
        print('erreurs', errs); await b.close()
asyncio.run(main())
