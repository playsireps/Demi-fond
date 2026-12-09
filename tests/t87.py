import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8787"
R={}
A=[35]*6; B=[25,28,32,38,42,45]; C=[45,42,38,32,28,25]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        ids=await pg.evaluate("""(()=>{ window.__t=Date.now(); Date.now=()=>window.__t; closeModal(); S.role='prof'; ui.unlocked=true; S.settings.countdown=false; S.settings.plotDist=100; S.settings.soucoupe=true; S.settings.scoring.contratMode='choisi';
          S.settings.courses.push({id:'cR',name:'Régularité 600',type:'time',periods:[{dur:240,pct:85}],rest:0}); S.currentCourseId='cR';
          const L=cls().students; L.forEach((s,i)=>s.runs=i<4); L.slice(0,4).forEach(s=>s.vma=12);
          const r=ctRace(); r.att={c:{min:80,max:90}}; persist(); go('course'); return L.slice(0,4).map(s=>s.id);})()""")
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); t0=await pg.evaluate("race().chrono.startedAt")
        ev=[]
        for i,a in enumerate([A,B,C]):
            t=0
            for x in a: t+=x; ev.append((t,i))
        for t,i in sorted(ev):
            await pg.evaluate(f"window.__t={t0}+{t}*1000"); await pg.click(f"#tile-{ids[i]} .st-main"); await pg.wait_for_timeout(15)
        st=lambda i: f"(R=>R.ok?{{lab:R.lab, cv:+R.cv.toFixed(1), chg:+R.chg.toFixed(1), evo:+R.evo.toFixed(1), vm:+R.vm.toFixed(2), amp:+R.amp.toFixed(1), sd:+R.sd.toFixed(1), mt:R.mt, tMin:R.tMin, tMax:R.tMax, zP:R.zP, zT:R.zT, eAm:R.eAm!=null?+R.eAm.toFixed(1):null, exp:R.exp, conf:R.conf}}:R)(regStats(cls().students.find(x=>x.id==='{ids[i]}')))"
        for i,n in enumerate(["A","B","C"]): R[f"1 {n}"]=await pg.evaluate(st(i))
        # 2. Stratégie attendue « accélération progressive » pour C (niveau élève) : conformité et référence évolutive
        await pg.evaluate("go('projet','pilotage')"); await pg.wait_for_timeout(150)
        await pg.click(f'[data-action="ctDet"][data-sid="{ids[2]}"]'); await pg.wait_for_timeout(150)
        await pg.select_option(f'select[data-att="s"][data-key="{ids[2]}"]','prog'); await pg.wait_for_timeout(150)
        R['2 C stratégie attendue progressive']=await pg.evaluate(st(2))
        R['2b référence évolutive (début, fin)']=await pg.evaluate(f"(s=>[attRef(s,0,0).c, attRef(s,0,1).c])(cls().students.find(x=>x.id==='{ids[2]}'))")
        R['2c pilotage colonne régularité']=await pg.evaluate("[...document.querySelectorAll('.ct-pil > tbody > tr:not(.ct-det)')].slice(0,4).map(tr=>tr.children[6].innerText.replace(/\\n/g,' | '))")
        # 6. Archivage et historique
        await pg.evaluate(f"S.currentCourseId='cR'; S.history=S.history.filter(h=>h.courseId!=='cR'); archive()")
        R['6 archive rg (B)']=await pg.evaluate(f"S.history.find(h=>h.courseId==='cR').results.find(r=>r.sid==='{ids[1]}').rg")
        await pg.evaluate("go('bilans','historique'); ui.histOpen=S.history.find(h=>h.courseId==='cR').id; renderHistorique()"); await pg.wait_for_timeout(150)
        R['6b historique']=await pg.evaluate("[...document.querySelectorAll('#main table table tbody tr')].slice(0,3).map(tr=>tr.lastElementChild.innerText.replace(/\\n/g,' | '))")
        # 3. Seuils réglables : élève au ralentissement léger (35 → 38 s), course dédiée
        await pg.evaluate(f"""(()=>{{ S.settings.courses.push({{id:'cM',name:'Léger',type:'time',periods:[{{dur:300,pct:85}}],rest:0}}); S.currentCourseId='cM'; const r=race(); r.chrono.status='running'; r.chrono.acc=0; r.chrono.startedAt=window.__t; r.evRun=r.chrono.startedAt; const t0=r.chrono.startedAt; let t=0; [35,36,35,37,36,38].forEach(x=>{{ t+=x; window.__t=t0+t*1000; addPlot('{ids[3]}',0,1); }}); r.chrono.status='done'; persist(); go('bilans','passages'); }})()""")
        await pg.wait_for_timeout(200)
        before=await pg.evaluate(f"(R=>[R.lab,+R.chg.toFixed(1),+R.cv.toFixed(1)])(regStats(cls().students.find(x=>x.id==='{ids[3]}')))")
        await pg.fill('input[data-regk="stab"]','10'); await pg.dispatch_event('input[data-regk="stab"]','change'); await pg.wait_for_timeout(150)
        after=await pg.evaluate(f"(R=>[R.lab,+R.chg.toFixed(1),+R.cv.toFixed(1)])(regStats(cls().students.find(x=>x.id==='{ids[3]}')))")
        R['3 seuil stabilité 5 % → 10 % (lab, début→fin, CV)']=[before, after, await pg.evaluate("JSON.stringify(REG())")]
        await pg.fill('input[data-regk="stab"]','5'); await pg.dispatch_event('input[data-regk="stab"]','change'); await pg.wait_for_timeout(100)
        await pg.evaluate("S.currentCourseId='cR'; go('bilans','passages')"); await pg.wait_for_timeout(150)
        # 4. Écran : tableau classe, graphique, indicateurs, multi-courses
        R['4 tableau classe (élève, stratégie)']=await pg.evaluate("[...document.querySelectorAll('.panel table')][0] ? [...document.querySelectorAll('.panel')[1].querySelectorAll('tbody tr')].slice(0,4).map(tr=>tr.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' ')) : 'absent'")
        await pg.click(f'[data-action="psgSel"][data-sid="{ids[2]}"]'); await pg.wait_for_timeout(200)
        R['4b graphique C (polygone évolutif, segments réalisés, tirets projet)']=await pg.evaluate("(g=>g?[g.querySelectorAll('polygon').length, g.querySelectorAll('line[stroke=\"#E07000\"]').length, g.querySelectorAll('line[stroke-dasharray=\"7 5\"]').length]:'absent')(document.querySelector('.rg-chart'))")
        R['4c indicateurs affichés']=await pg.evaluate("[...document.querySelectorAll('.rg-ind .l')].map(x=>x.innerText)")
        R['4d élève sans temps']=await pg.evaluate(f"regLabel(regStats(cls().students.find(x=>x.id==='{ids[3]}')))")
        # 5. Distances inégales (soucoupes) : allure normalisée
        await pg.evaluate(f"""(()=>{{ S.currentCourseId='cR'; const id='{ids[3]}', r=race(); r.chrono.status='running'; r.chrono.acc=0; r.chrono.startedAt=window.__t; r.evRun=window.__t; const t0=r.chrono.startedAt; [[20,0.5],[40,0.5],[75,1],[110,1]].forEach(([t,d])=>{{ window.__t=t0+t*1000; addPlot(id,0,d); }}); }})()""")
        R['5 distances inégales']=await pg.evaluate(f"(R=>[R.n, R.eq, R.mt, +R.mp.toFixed(1), +R.cv.toFixed(1), R.lab])(regStats(cls().students.find(x=>x.id==='{ids[3]}')))")
        # 7. Tablette élève : stratégie attendue affichée
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); S.tabletSel=null; ui.pjMe={json.dumps(ids[2])}; S.currentCourseId='cR'; ui.view='projetEl'; renderPjEleve()"); await pg2.wait_for_timeout(200)
        R['7 élève C : bloc attendu']=await pg2.evaluate("(document.querySelector('.ct-me')||{}).innerText")
        # 8. Fractionné (2 séries) : stratégie sur l'ensemble
        await pg.evaluate("""S.settings.courses.push({id:'cF2',name:'2x400',type:'time',periods:[{dur:120,pct:90},{dur:120,pct:90}],rest:60}); S.currentCourseId='cF2'; persist(); go('course')""")
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); t1=await pg.evaluate("race().chrono.startedAt")
        for t in [30,60,90,120]:
            await pg.evaluate(f"window.__t={t1}+{t}*1000; addPlot('{ids[0]}',0,1)")
        for t in [30,60,90,120]:
            await pg.evaluate(f"window.__t={t1}+(180+{t})*1000; addPlot('{ids[0]}',1,1)")
        R['8 fractionné 2 séries régulières']=await pg.evaluate(f"(R=>[R.n,R.lab,+R.cv.toFixed(1)])(regStats(cls().students.find(x=>x.id==='{ids[0]}')))")
        await pg.evaluate(f"ui.psgSid='{ids[0]}'; go('bilans','passages')"); await pg.wait_for_timeout(200)
        R['8b graphique : séparation de séries']=await pg.evaluate("[...document.querySelectorAll('.rg-chart text')].some(t=>t.textContent==='S2')")
        R['erreurs JS']=errs; await b.close()
try:
    asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
