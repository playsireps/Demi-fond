import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1200}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('prep','prog')"); await pg.wait_for_timeout(200)
        print('neuf', await pg.evaluate("cyclePlan().map(q=>[q.title,q.items.length,q.pil.length]).slice(0,3)"), await pg.evaluate("document.querySelectorAll('.pg-chip.on').length"))
        # ancienne séquence proposée, une séance modifiée
        await pg.evaluate("const cy=CY(); cy.plan=oldDefaultPlan(8); cy.plan[1].date='2026-12-01'; cy.planV=undefined; persist(); render()"); await pg.wait_for_timeout(200)
        print('migration', await pg.evaluate("cyclePlan().map(q=>[q.title.slice(0,12),q.items.length,q.pil.length])"))
        await pg.click('[data-action=progReset]'); await pg.click('[data-action=modalOk]'); await pg.wait_for_timeout(200)
        print('vidée', await pg.evaluate("cyclePlan().every(q=>!q.title&&!q.items.length&&!q.pil.length&&!q.date)"), await pg.evaluate("document.querySelector('[data-pg=title]').placeholder"))
        print(errs); await b.close()
asyncio.run(main())
