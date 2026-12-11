import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1024,"height":768}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        s=await pg.evaluate("const s=runners()[0]; [s.id,s.vma]"); sid=s[0]; R['élève']=s
        for i,lab in [(0,'durée fixe'),(2,'distance fixe'),(1,'balise')]:
            await pg.evaluate(f"S.currentCourseId=S.settings.courses[{i}].id; if({i}===1){{course().bal=true; course().balT=60;}} ctRace().att.s={{'{sid}':{{min:80,max:90}}}}; ui.animer=false; go('course')"); await pg.wait_for_timeout(350)
            R[lab+' normal']=await pg.evaluate(f"(document.querySelector('#tile-{sid} .st-att')||{{innerText:'—'}}).innerText")
            await pg.evaluate("ui.animer=true; render()"); await pg.wait_for_timeout(350)
            R[lab+' Animer']=await pg.evaluate(f"(e=>e?[e.innerText, getComputedStyle(e).display, e.getBoundingClientRect().width>0]:'—')(document.querySelector('#tile-{sid} .st-att'))")
            await pg.screenshot(path=f"/tmp/att_{i}.png")
        await pg.evaluate(f"ctRace().att.s={{}}; S.currentCourseId=S.settings.courses[0].id; ui.animer=false; go('course')"); await pg.wait_for_timeout(300)
        R['sans attendu individuel (série)']=await pg.evaluate(f"(document.querySelector('#tile-{sid} .st-att')||{{innerText:'—'}}).innerText")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
