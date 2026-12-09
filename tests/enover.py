import asyncio
from playwright.async_api import async_playwright
V=["home","eps","perso","boite","epsAvant","epsPendant","epsApres","epsParcours","carnet","reglEl","pPrep","pLib","pSeance","pEchauf","pRecup","pCarnet","pBuilder","pFam","pSecu","tCalc","tTime","tSw","tRpe","tLex","tBdList","tQuizList","tCards","tKnow","pPass"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":390,"height":844}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        await pg.evaluate(f"S.role='eleve'; applySeance({pkt}); persist(); S.lang='en'; render();")
        bad=[]
        for v in V:
            await pg.evaluate(f"closeModal(); go('{v}')"); await pg.wait_for_timeout(120)
            if await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"): bad.append(v)
        await pg.evaluate("go('home')"); await pg.wait_for_timeout(200); await pg.screenshot(path="/tmp/en_phone.png")
        print('débordements',bad,'erreurs',errs); await b.close()
asyncio.run(main())
