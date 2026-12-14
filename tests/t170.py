import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1024,768,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1200)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentCourseId=S.settings.courses[0].id; race().chrono.status='idle'; persist(); go('course')"); await pg.wait_for_timeout(400)
            R[tag+' fermé']=await pg.evaluate("[!!document.querySelector('.chr-set'), document.querySelector('.chr-set').open]")
            await pg.click(".chr-set > summary"); await pg.wait_for_timeout(300)
            R[tag+' ouvert']=await pg.evaluate("[document.querySelector('.chr-set').open, [...document.querySelectorAll('.chr-set h3')].map(x=>x.innerText)]")
            pen0=await pg.evaluate("document.querySelectorAll('#tilesDemo button').length")
            await pg.click("#pen"); await pg.wait_for_timeout(400)
            R[tag+' pénalités cochées → boutons de la tuile']=await pg.evaluate(f"[{pen0}, document.querySelectorAll('#tilesDemo button').length, S.settings.scoring.pen, ui.view, !!document.querySelector('.chr-set[open]')]")
            await pg.click("#pen"); await pg.wait_for_timeout(400)
            await pg.click("[data-action=distMode][data-v=paliers]"); await pg.wait_for_timeout(400)
            R[tag+' paliers']=await pg.evaluate("[S.settings.scoring.distMode, ui.view, document.querySelectorAll('.chr-set [data-pal]').length]")
            await pg.click("[data-action=distMode][data-v=perPlot]"); await pg.wait_for_timeout(400)
            await pg.fill("#ptsPerPlot","2"); await pg.press("#ptsPerPlot","Tab"); await pg.wait_for_timeout(400)
            R[tag+' points par plot']=await pg.evaluate("[S.settings.scoring.ptsPerPlot, ui.view, !!document.querySelector('#tilesDemo')]")
            so=await pg.evaluate("souOn(course())")
            await pg.click(".chr-set [data-copt=souc]"); await pg.wait_for_timeout(400)
            R[tag+' soucoupes']=await pg.evaluate(f"[{str(so).lower()}, souOn(course()), ui.view]")
            await pg.click(".chr-set [data-copt=souc]"); await pg.wait_for_timeout(300)
            if tag=="tab":
                el=await pg.query_selector(".chr-demo"); await el.screenshot(path="/tmp/t170_set.png")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.evaluate("go('prep','points')"); await pg.wait_for_timeout(300)
            R[tag+' page Barème intacte']=await pg.evaluate("[ui.view, (document.querySelector('#main section h2')||{}).innerText]")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
