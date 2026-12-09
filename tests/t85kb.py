import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366})
        await pg.goto("http://localhost:8785/index.html"); await pg.wait_for_timeout(1300)
        sid=await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; S.settings.scoring.contratMode='choisi'; S.settings.scoring.targetUnit='pct';
          const c={id:'ctK',name:'K',type:'time',periods:[{dur:360,pct:85}],rest:0}; S.settings.courses.push(c); S.currentCourseId='ctK'; const id=cls().students[0].id; ui.ctOpen={}; ui.ctOpen[id]=true; go('projet','contrats'); id""")
        await pg.wait_for_timeout(300)
        await pg.click(f"#tg-{sid}-0"); await pg.keyboard.type("85"); await pg.keyboard.press("Tab"); await pg.wait_for_timeout(300)
        a=await pg.evaluate(f"[race().targets['{sid}'], ctRace().pinit['{sid}']||null]")
        await pg.evaluate(f"ui.ctOpen['{sid}']=true; renderVma()"); await pg.click(f"#tg-{sid}-0", click_count=3); await pg.keyboard.type("92"); await pg.keyboard.press("Tab"); await pg.wait_for_timeout(300)
        b2=await pg.evaluate(f"[race().targets['{sid}'], (ctRace().pinit['{sid}']||{{}}).v||null]")
        print(json.dumps({"1re saisie au clavier":a,"modification":b2})); await b.close()
asyncio.run(main())
