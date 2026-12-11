import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        ctx=await b.new_context(viewport={"width":1440,"height":1200}); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; ui.attDet=true; S.settings.scoring.contratMode='choisi'; S.currentCourseId=S.settings.courses[0].id; const pl=cyclePlan()[0]; pl.date=todayKey(); pl.items=['course:'+S.settings.courses[0].id,'course:'+S.settings.courses[2].id]; persist(); go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['1 chasubles']=await pg.evaluate("[7,8,8.5,9,10.5,11,12,13.5,14,15,16.5,17,18,19.5,21].map(v=>v+':'+chasubleOf(v)[1])")
        await pg.click('[data-action=makeTeams]'); await pg.wait_for_timeout(250)
        R['2 équipes par VMA']=await pg.evaluate("cls().students.slice(0,6).map(s=>s.prenom+' '+s.vma+' → '+s.equipe)")
        R['2b colonnes']=await pg.evaluate("[...document.querySelectorAll('.dnd-col .dnd-h b')].map(b=>b.innerText)")
        first=await pg.evaluate("document.querySelector('.dnd-col .tc-dot').dataset.team")
        await pg.click('.dnd-col .tc-dot'); await pg.wait_for_timeout(200)
        R['3 palette']=await pg.evaluate("document.querySelectorAll('.tc-pal .tc-sw').length")
        await pg.click('.tc-pal [data-v=Violet]'); await pg.wait_for_timeout(200)
        R['3b couleur changée']=await pg.evaluate(f"[{json.dumps(first)}, cls().students.filter(s=>s.equipe==='Violet').length, [...document.querySelectorAll('.dnd-col .dnd-h b')].map(b=>b.innerText)]")
        # équipe au nom libre
        await pg.evaluate("cls().students[0].equipe='Les Gazelles'; persist(); render()"); await pg.wait_for_timeout(150)
        await pg.evaluate("[...document.querySelectorAll('.tc-dot')].find(b=>b.dataset.team==='Les Gazelles').click()"); await pg.wait_for_timeout(150)
        await pg.click('.tc-pal [data-v=Orange]'); await pg.wait_for_timeout(150)
        R['3c nom libre gardé, couleur orange']=await pg.evaluate("[cls().students[0].equipe, teamColor('Les Gazelles')]")
        # tableau
        sid=await pg.evaluate("runners()[1].id")
        R['4 attendus de la leçon']=await pg.evaluate(f"[...document.querySelectorAll('[data-catt=\"{sid}\"]')].map(i=>i.closest('label').querySelector('span').innerText+' '+(i.value||i.placeholder)).join(' · ')")
        await pg.fill(f'[data-cproj="{sid}"]','90'); await pg.dispatch_event(f'[data-cproj="{sid}"]','change'); await pg.wait_for_timeout(200)
        R['5a durée fixe']=await pg.evaluate(f"document.querySelector('[data-cproj=\"{sid}\"]').closest('td').innerText.trim()")
        await pg.evaluate("S.currentCourseId=S.settings.courses[2].id; render()"); await pg.wait_for_timeout(200)
        await pg.fill(f'[data-cproj="{sid}"]','90'); await pg.dispatch_event(f'[data-cproj="{sid}"]','change'); await pg.wait_for_timeout(200)
        R['5b distance fixe']=await pg.evaluate(f"document.querySelector('[data-cproj=\"{sid}\"]').closest('td').innerText.trim()")
        await pg.evaluate("S.currentCourseId=S.settings.courses[1].id; course().bal=true; course().balT=60; render()"); await pg.wait_for_timeout(200)
        await pg.fill(f'[data-cproj="{sid}"]','90'); await pg.dispatch_event(f'[data-cproj="{sid}"]','change'); await pg.wait_for_timeout(200)
        R['5c balise']=await pg.evaluate(f"[runners()[1].vma, document.querySelector('[data-cproj=\"{sid}\"]').closest('td').innerText.trim()]")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await pg.evaluate("S.currentCourseId=S.settings.courses[0].id; go('prep','eleves')"); await pg.wait_for_timeout(200)
        await pg.evaluate("document.querySelector('#grp').scrollIntoView()"); await pg.screenshot(path="/tmp/grp122.png")
        await b.close()
asyncio.run(main())
