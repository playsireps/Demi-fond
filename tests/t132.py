import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentCourseId=S.settings.courses[0].id; const q=cyclePlan()[0]; q.date=todayKey(); q.items=['course:'+S.settings.courses[0].id,'course:'+S.settings.courses[2].id]; persist(); go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['ordre des blocs']=await pg.evaluate("[...document.querySelectorAll('#main > section, #main > div')].map(x=>x.className.split(' ')[0]+(x.classList.contains('stu-console')?':console':'')).slice(0,5)")
        R['options console']=await pg.evaluate("[...document.querySelectorAll('.stu-console .sto b')].map(x=>x.innerText)")
        R['en-tête attendu']=await pg.evaluate("[...document.querySelectorAll('.att-th .att-hc')].map(x=>x.innerText.trim()+'='+x.querySelector('input').value)")
        c3=await pg.evaluate("S.settings.courses[2].id"); sid=await pg.evaluate("runners()[0].id")
        await pg.fill(f".att-th [data-cid='{c3}']","90"); await pg.dispatch_event(f".att-th [data-cid='{c3}']","change"); await pg.wait_for_timeout(300)
        R['C3 classe 90, course active inchangée']=await pg.evaluate(f"[JSON.stringify(raceFor(cls(),'{c3}').att.c), course().name, JSON.stringify(ctRace().att.c||null)]")
        R['cellule vue simple']=await pg.evaluate("document.querySelector('.stu-t tbody .att-all').innerText.split('\\n')")
        await pg.click(".att-th [data-action=attDet]"); await pg.wait_for_timeout(300)
        R['détail : saisies']=await pg.evaluate(f"document.querySelectorAll('[data-catt]').length+' pour '+runners().length+' élèves × 2 courses'")
        await pg.fill(f"[data-catt='{sid}'][data-cid='{c3}']","95"); await pg.dispatch_event(f"[data-catt='{sid}'][data-cid='{c3}']","change"); await pg.wait_for_timeout(300)
        R['élève C3']=await pg.evaluate(f"[JSON.stringify(raceFor(cls(),'{c3}').att.s['{sid}']), JSON.stringify((ctRace().att.s||{{}})['{sid}']||null)]")
        await pg.click(".att-th [data-action=attDet]"); await pg.wait_for_timeout(300)
        R['cellule après']=await pg.evaluate("document.querySelector('.stu-t tbody .att-all').innerText.split('\\n')")
        # projet lié
        await pg.fill(f"[data-cproj='{sid}']","88"); await pg.dispatch_event(f"[data-cproj='{sid}']","change"); await pg.wait_for_timeout(300)
        await pg.evaluate("ui.projOpen=true; go('course')"); await pg.wait_for_timeout(400)
        R['Leçon du jour : projet']=await pg.evaluate(f"(e=>e?[e.value, e.closest('tr').children[2].innerText]:'absent')(document.querySelector('.proj-p [data-cproj=\"{sid}\"]'))")
        await pg.fill(f".proj-p [data-cproj='{sid}']","92"); await pg.dispatch_event(f".proj-p [data-cproj='{sid}']","change"); await pg.wait_for_timeout(300)
        await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['tableau : projet']=await pg.evaluate(f"[document.querySelector('[data-cproj=\"{sid}\"]').value, JSON.stringify(race().targets['{sid}'])]")
        await pg.screenshot(path="/tmp/t132_tab.png")
        # séquence et piste
        R['Je prépare']=await pg.evaluate("SECT.u2.tabs.map(t=>t[1])")
        await pg.evaluate("go('prep','prog')"); await pg.wait_for_timeout(300)
        R['séquence : piste repliée en tête']=await pg.evaluate("(e=>[!!e, e&&e.open, e&&e.querySelector('summary').innerText, [...document.querySelectorAll('#main > *')].findIndex(x=>x===e)])(document.querySelector('.pg-piste'))")
        await pg.click(".pg-piste summary"); await pg.wait_for_timeout(300)
        R['ouverte']=await pg.evaluate("[document.querySelector('.pg-piste').open, !!document.querySelector('.pg-piste #plotDist')]")
        await pg.fill("#plotDist","25"); await pg.dispatch_event("#plotDist","change"); await pg.wait_for_timeout(400)
        R['plots changés, reste sur la séquence']=await pg.evaluate("[S.settings.plotDist, ui.sub, !!document.querySelector('.prog-card'), document.querySelector('.pg-piste summary').innerText]")
        await pg.evaluate("S.settings.plotDist=50; persist(); ui.pisteOpen=false; go('home'); ui.ckTab='avant'; render()"); await pg.wait_for_timeout(300)
        await pg.click(".ck-cond [data-sub=piste]"); await pg.wait_for_timeout(300)
        R['ancien lien Régler la piste']=await pg.evaluate("[ui.view, ui.sub, document.querySelector('.pg-piste').open]")
        await pg.screenshot(path="/tmp/t132_seq.png")
        # bilans
        await pg.evaluate(f"""(()=>{{const k=cls(), d=dayKey(); const c=S.settings.courses[0]; const D=cnStu('{sid}'); D.s[c.id+':0']={{ba:0,br:1,r:{{borg:2}}}}; D.f.appris='Partir moins vite'; const A=autoData(null,d); A['{sid}']={{deg:{{}},ctx:{{}}}}; pilOn().slice(0,3).forEach((q,i)=>A['{sid}'].deg[q.id]=i+2); EVC().mode='auto'; PJ().est=true; persist(); go('bilans','seance');}})()""")
        await pg.wait_for_timeout(400)
        R['bilans : en-têtes']=await pg.evaluate("[...document.querySelectorAll('.el-data thead th')].map(x=>x.innerText)")
        R['bilans : ligne élève']=await pg.evaluate(f"[...[...document.querySelectorAll('.el-data tbody tr')].find(r=>r.innerText.includes(runners()[0].prenom)).children].map(x=>x.innerText.replace(/\\n/g,' | '))")
        await pg.evaluate("document.querySelector('.el-data').scrollIntoView()"); await pg.wait_for_timeout(200)
        await pg.screenshot(path="/tmp/t132_bil.png")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
