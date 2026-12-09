import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8784/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.settings.countdown=false; selCourseId=null; S.currentCourseId=S.settings.courses[1].id; go('home')")
        await pg.click("#profNav .pn.chrono"); await pg.wait_for_timeout(400)
        await pg.evaluate("race().chrono.status!=='idle' && (race().chrono.status='idle', race().chrono.acc=0)")
        await pg.evaluate("render()"); await pg.wait_for_timeout(300)
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); await pg.wait_for_timeout(500)
        res=[]
        for lab in ["Accueil","Élèves","Leçons","Bilans","Chrono"]:
            await pg.click(f'#profNav .pn:has-text("{lab}")'); await pg.wait_for_timeout(700)
            r=await pg.evaluate("({v:ui.view, s:ui.sub, st:race().chrono.status, t:+elapsed().toFixed(1), dot:!!document.querySelector('#profNav .dot'), cur:(document.querySelector('#profNav [aria-current]')||{}).innerText})")
            res.append(r)
        # pages univers et paramètres par clics, chrono toujours en marche
        await pg.click('#profNav .pn:has-text("Accueil")'); await pg.wait_for_timeout(400)
        await pg.click('.uni-card button[data-sub="evalue"]'); await pg.wait_for_timeout(400)
        u=await pg.evaluate("[ui.view,ui.sub,race().chrono.status]")
        await pg.click('#tbNav [data-view="params"]'); await pg.wait_for_timeout(400)
        pr=await pg.evaluate("[ui.view,race().chrono.status,+elapsed().toFixed(1), !!document.getElementById('jsonFile'), !!document.getElementById('shareFile'), !!document.getElementById('newPin')]")
        # changement de course bloqué pendant la course
        await pg.click('#profNav .pn:has-text("Accueil")'); await pg.evaluate("ui.ckTab='pendant'; render()"); await pg.wait_for_timeout(300)
        dis=await pg.evaluate("[...document.querySelectorAll('#main [data-action=selCourse]')].map(b=>b.disabled)")
        print(json.dumps({"nav":res,"univers":u,"params":pr,"selCourse_desactive_pendant_course":dis,"erreurs":errs},ensure_ascii=False))
        await b.close()
asyncio.run(main())
