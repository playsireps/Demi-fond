import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
        await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; S.settings.scoring.contratMode='impose'; cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); const p=cyclePlan()[0]; p.date=todayKey(); p.items=['course:'+S.settings.courses[0].id]; persist(); go('prep','lecon')""")
        await pg.wait_for_timeout(300)
        row="[...document.querySelectorAll('.lec-step')].filter(x=>/Projet de l/.test(x.innerText)).map(x=>[x.querySelector('.hint').innerText,[...x.querySelectorAll('button')].map(b=>b.innerText)])[0]"
        R['ligne désactivée']=await pg.evaluate(row)
        await pg.evaluate("go('projet','projEl')"); await pg.wait_for_timeout(300)
        R['page si désactivé']=await pg.evaluate("[...document.querySelectorAll('#main > section h2')].map(x=>x.innerText)")
        await pg.click(".pj-off [data-action=ckCmode]"); await pg.wait_for_timeout(300)
        R['après activation']=await pg.evaluate("[imposed(), [...document.querySelectorAll('#main > section h2')].map(x=>x.innerText.slice(0,45)), !!document.querySelector('#ctPil')]")
        await pg.evaluate("go('projet','contrats')"); await pg.wait_for_timeout(300)
        R['attentes : suivi individualisé']=await pg.evaluate("[!!document.querySelector('#ctPil'), !!document.querySelector('.pj-val'), [...document.querySelectorAll('#main > section h2, #main h3')].map(x=>x.innerText.slice(0,40))]")
        await pg.evaluate("go('prep','lecon')"); await pg.wait_for_timeout(300)
        R['ligne activée']=await pg.evaluate(row)
        await pg.click(".lec-step:has-text(\"Projet de l'élève\") .sto-sw"); await pg.wait_for_timeout(300)
        R['désactivée depuis la leçon']=await pg.evaluate("["+row+", imposed()]")
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
