import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        ctx=await b.new_context(viewport={"width":1280,"height":1200}); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; ui.attDet=true; S.settings.scoring.contratMode='choisi'; S.currentCourseId=S.settings.courses[0].id; go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['1 onglets Mes élèves']=await pg.evaluate("[...document.querySelectorAll('.tabs .tab')].map(t=>t.innerText)")
        R['1b groupes sous le tableau']=await pg.evaluate("(()=>{const t=document.querySelector('table.stu-t'), g=document.querySelector('#grp'); return [!!g, !!(t && g && (t.compareDocumentPosition(g) & 4))]})()")
        R['1c en-têtes']=await pg.evaluate("[...document.querySelectorAll('table.stu-t thead th')].map(t=>t.innerText.split('\\n')[0]).slice(6,11)")
        await pg.evaluate("go('prep','groupes')"); await pg.wait_for_timeout(300)
        R['1d ancien lien groupes']=await pg.evaluate("[ui.sub, !!document.querySelector('#grp'), [...document.querySelectorAll('.tabs .tab.on')].map(t=>t.innerText)]")
        sid=await pg.evaluate("runners()[0].id")
        await pg.fill(f'[data-catt="{sid}"]','80-90'); await pg.dispatch_event(f'[data-catt="{sid}"]','change'); await pg.wait_for_timeout(200)
        R['2 attendu']=await pg.evaluate(f"[ctRace().att.s['{sid}'], ctAtt(runners()[0],0).src]")
        await pg.fill(f'[data-cproj="{sid}"]','88'); await pg.dispatch_event(f'[data-cproj="{sid}"]','change'); await pg.wait_for_timeout(200)
        R['2b projet toute la course']=await pg.evaluate(f"[race().targets['{sid}'], P().length, document.querySelector('[data-cproj=\"{sid}\"]').closest('td').innerText.trim()]")
        await pg.check(f'[data-forme="{sid}"]'); await pg.wait_for_timeout(150)
        R['2c forme']=await pg.evaluate(f"[isForme('{sid}'), targetPct('{sid}',0)]")
        await pg.select_option('#ctCourse', await pg.evaluate("S.settings.courses[2].id")); await pg.wait_for_timeout(250)
        R['2d course distance']=await pg.evaluate(f"[course().name, isDist(), (document.querySelector('[data-cproj=\"{sid}\"]')||{{}}).placeholder]")
        await pg.evaluate("S.currentCourseId=S.settings.courses[0].id; go('projet','contrats')"); await pg.wait_for_timeout(300)
        R['3 contrats : toute la course']=await pg.evaluate(f"(document.querySelector('[data-pjall=\"{sid}\"][data-u=pct]')||{{}}).value")
        sid2=await pg.evaluate("runners()[1].id")
        await pg.fill(f'[data-pjall="{sid2}"][data-u=pl]','12'); await pg.dispatch_event(f'[data-pjall="{sid2}"][data-u=pl]','change'); await pg.wait_for_timeout(200)
        R['3b 12 plots partout']=await pg.evaluate(f"[race().plotTargets['{sid2}'], document.querySelector('[data-pjall=\"{sid2}\"][data-u=pct]').value]")
        await pg.click(f'[data-action=pjSerT][data-sid="{sid2}"]'); await pg.wait_for_timeout(200)
        R['3c série par série']=await pg.evaluate(f"document.querySelectorAll('[data-pjp][data-sid=\"{sid2}\"][data-u=pct]').length")
        # élève : J'observe → J'anime
        pk=await pg.evaluate("JSON.stringify(seancePacket())")
        ctx2=await b.new_context(viewport={"width":768,"height":1024}); pg2=await ctx2.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1500)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pk}); persist(); ui.epsObs=runners()[0].id; go('epsObs')"); await pg2.wait_for_timeout(300)
        R['4 bouton J anime']=await pg2.evaluate("!!document.querySelector('[data-action=obsAnim]')")
        await pg2.evaluate("(document.querySelector('[data-action=obsAnim]')||{click(){}}).click()"); await pg2.wait_for_timeout(300)
        R['4b ouvre le chrono en grand']=await pg2.evaluate("[ui.view, !!ui.animer, document.body.className]")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(200); await pg.screenshot(path="/tmp/el121.png")
        await b.close()
asyncio.run(main())
