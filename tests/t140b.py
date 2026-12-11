import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]
        pg=await b.new_page(viewport={"width":390,"height":844}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1300)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); ctRace().att.c={min:85,max:85}; persist(); go('course')"); await pg.wait_for_timeout(500)
        sid=await pg.evaluate("runners()[0].id")
        await pg.click(f"#tile-{sid} [data-f=ba]"); await pg.wait_for_timeout(200)
        await pg.click(f"#tile-{sid} [data-f=ba]"); await pg.wait_for_timeout(200)
        await pg.click(f"#tile-{sid} [data-f=a]"); await pg.wait_for_timeout(200)
        print(await pg.evaluate(f"[document.querySelector('#tile-{sid}').innerText.replace(/\\n/g,' ⏎ '), JSON.stringify(flagsOf('{sid}', activePeriod()))]"))
        await pg.evaluate(f"document.querySelector('#tile-{sid}').scrollIntoView({{block:'center'}})"); await pg.wait_for_timeout(200)
        await pg.screenshot(path="/tmp/t140_phone.png")
        await pg.evaluate("S.lang='en'; render()"); await pg.wait_for_timeout(400)
        print(await pg.evaluate(f"document.querySelector('#tile-{sid}').innerText.replace(/\\n/g,' ⏎ ')"))
        print('erreurs',errs); await b.close()
asyncio.run(main())
