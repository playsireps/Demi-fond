import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8787"
R={}
A=[35]*6; B=[25,28,32,38,42,45]; C=[45,42,38,32,28,25]
def cum(a):
    o=[];t=0
    for x in a: t+=x; o.append(t)
    return o
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        ids=await pg.evaluate("""(()=>{ window.__t=Date.now(); const _n=Date.now; Date.now=()=>window.__t;
          closeModal(); S.role='prof'; ui.unlocked=true; S.settings.countdown=false; S.settings.plotDist=100; S.settings.soucoupe=false; S.settings.gridView='tiles'; S.settings.scoring.contratMode='choisi';
          S.settings.courses.push({id:'cR',name:'Régularité 600',type:'time',periods:[{dur:240,pct:85}],rest:0}); S.currentCourseId='cR';
          const L=cls().students; L.forEach(s=>s.runs=false); const T=L.slice(0,3); T.forEach(s=>{s.runs=true; s.vma=12;});
          const r=ctRace(); T.forEach(s=>{ r.att.s=r.att.s||{}; }); race().targets[T[0].id]=[86]; persist(); go('course'); return T.map(s=>s.id);})()""")
        await pg.wait_for_timeout(300)
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); await pg.wait_for_timeout(200)
        t0=await pg.evaluate("race().chrono.startedAt")
        evs=sorted([(t,i) for i,a in enumerate([A,B,C]) for t in cum(a)])
        for t,i in evs:
            await pg.evaluate(f"window.__t={t0}+{t}*1000"); await pg.click(f"#tile-{ids[i]} .st-main"); await pg.wait_for_timeout(30)
        rows=await pg.evaluate(f"{json.dumps(ids)}.map(id=>psgRows(cls().students.find(x=>x.id===id),0).map(q=>[q.cum,q.t,q.dt,+q.v.toFixed(2),Math.round(q.pct)]))")
        R['1 A (régulier) [distance, cumulé, intermédiaire, km/h, %VMA]']=rows[0]
        R['1 B (ralentit) intermédiaires']=[q[2] for q in rows[1]]
        R['1 C (accélère) intermédiaires']=[q[2] for q in rows[2]]
        R['1b même performance finale']=[ (rows[i][-1][0], rows[i][-1][1]) for i in range(3)]
        R['1c compteurs']=await pg.evaluate(f"{json.dumps(ids)}.map(id=>countsOf(id)[0])")
        R['1d écarts au projet (A : projet 86 %, VMA 12)']=await pg.evaluate(f"psgRows(cls().students.find(x=>x.id==='{ids[0]}'),0).map(q=>q.gPj)")
        # 2. Modes d'affichage, chrono non interrompu
        st=[]
        for m in ["int","exp","ess"]:
            await pg.click(f'[data-action="cmode"][data-v="{m}"]'); await pg.wait_for_timeout(150)
            st.append([m, await pg.evaluate("race().chrono.status"), await pg.evaluate(f"(document.querySelector('#tile-{ids[1]} .st-psg')||{{}}).innerText||''")])
        R['2 modes (statut chrono, tuile B)']=st
        # 3. Double appui : 2e appui 0,3 s plus tard → fusion ; puis Annuler
        await pg.evaluate(f"window.__t={t0}+215*1000"); await pg.click(f"#tile-{ids[0]} .st-main"); await pg.evaluate(f"window.__t={t0}+215.3*1000"); await pg.click(f"#tile-{ids[0]} .st-main"); await pg.wait_for_timeout(50)
        R['3 double appui (2 derniers passages : t, intermédiaire, remarque)']=await pg.evaluate(f"psgRows(cls().students.find(x=>x.id==='{ids[0]}'),0).slice(-2).map(q=>[q.t,q.dt,q.fx||'',q.merged||false])")
        await pg.click('[data-action="undo"]'); await pg.wait_for_timeout(80)
        R['3b Annuler : compteur et journal']=await pg.evaluate(f"[countsOf('{ids[0]}')[0], evOf('{ids[0]}').slice(-2).map(e=>e[4])]")
        # 4. Correction −1 : annulation traçable du dernier passage
        await pg.click('[data-action="mode"][data-v="minus"]'); await pg.click(f"#tile-{ids[0]} .st-main"); await pg.click('[data-action="mode"][data-v="plus"]'); await pg.wait_for_timeout(50)
        R['4 correction −1 : compteur, états du journal (0 actif, 1 annulé, 2 annulé par Annuler)']=await pg.evaluate(f"[countsOf('{ids[0]}')[0], evOf('{ids[0]}').map(e=>e[4]), psgRows(cls().students.find(x=>x.id==='{ids[0]}'),0).length]")
        # 5. Pause : passage sans temps
        await pg.evaluate(f"window.__t={t0}+220*1000"); await pg.click('#dock [data-action="chrono"][data-a="pause"]'); await pg.click(f"#tile-{ids[2]} .st-main"); await pg.wait_for_timeout(50)
        R['5 saisi pendant une pause']=await pg.evaluate(f"psgRows(cls().students.find(x=>x.id==='{ids[2]}'),0).slice(-1).map(q=>[q.t,q.fl])")
        await pg.click('[data-action="undo"]')
        # 6. Passages après la course : écran, passage oublié, annulation
        await pg.evaluate("go('bilans','passages')"); await pg.wait_for_timeout(200)
        await pg.click(f'[data-action="psgSel"][data-sid="{ids[1]}"]'); await pg.wait_for_timeout(150)
        R['6 tableau B (lignes)']=await pg.evaluate("document.querySelectorAll('.psg-t tbody tr').length")
        await pg.click(f'[data-action="psgMiss"][data-sid="{ids[1]}"][data-i="2"]'); await pg.wait_for_timeout(150); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(150)
        R['6b passage oublié après le 3e : compteur, segment suivant fusionné']=await pg.evaluate(f"[countsOf('{ids[1]}')[0], psgRows(cls().students.find(x=>x.id==='{ids[1]}'),0).slice(2,5).map(q=>[q.cum,q.t,q.dt,q.k,q.merged||false])]")
        await pg.click(f'[data-action="psgDel"][data-sid="{ids[1]}"][data-i="3"]'); await pg.wait_for_timeout(150); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(150)
        R['6c passage annulé : compteur, lignes']=await pg.evaluate(f"[countsOf('{ids[1]}')[0], psgRows(cls().students.find(x=>x.id==='{ids[1]}'),0).length]")
        # 7. Remise à zéro puis nouveau départ : anciens passages exclus
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(100)
        await pg.evaluate("chronoAction('reset')"); await pg.wait_for_timeout(100)
        await pg.click(f"#tile-{ids[2]} .st-main"); await pg.wait_for_timeout(50)
        R['7a chrono arrêté : passage sans temps']=await pg.evaluate(f"psgRows(cls().students.find(x=>x.id==='{ids[2]}'),0).slice(-1).map(q=>[q.t,q.fl])")
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); await pg.wait_for_timeout(50); t1=await pg.evaluate("race().chrono.startedAt")
        await pg.evaluate(f"window.__t={t1}+40*1000"); await pg.click(f"#tile-{ids[2]} .st-main"); await pg.wait_for_timeout(50)
        R['7b nouveau départ : [chronométrés, exclus (ancien départ), dernier t]']=await pg.evaluate(f"(r=>[r.filter(q=>q.t!=null).length, r.filter(q=>q.fl==='ancien').length, r[r.length-1].t])(psgRows(cls().students.find(x=>x.id==='{ids[2]}'),0))")
        # 8. Courses fractionnées : temps depuis le départ de chaque série (après récupération)
        await pg.evaluate("""S.settings.courses.push({id:'cF',name:'Fractionné',type:'time',periods:[{dur:60,pct:90},{dur:60,pct:90}],rest:30}); S.currentCourseId='cF'; persist(); go('course')""")
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); t2=await pg.evaluate("race().chrono.startedAt")
        await pg.evaluate(f"window.__t={t2}+20*1000"); await pg.click(f"#tile-{ids[0]} .st-main")
        await pg.evaluate(f"window.__t={t2}+(60+30+22)*1000; tick(); render()"); await pg.wait_for_timeout(100)
        await pg.click(f"#tile-{ids[0]} .st-main"); await pg.wait_for_timeout(50)
        R['8 fractionné : série, temps depuis le début de la série']=await pg.evaluate(f"evOf('{ids[0]}').map(e=>[e[0],e[1],e[8]])")
        # 9. Course à distance, départs différés : temps depuis le départ individuel
        await pg.evaluate("""S.settings.courses.push({id:'cDd',name:'800 différé',type:'dist',periods:[{dist:800,pct:90}],rest:0,start:{mode:'stagger',interval:10,order:'nom'}}); S.settings.trackLen=200; S.currentCourseId='cDd'; persist(); go('course')""")
        await pg.wait_for_timeout(200)
        so=await pg.evaluate("!!document.querySelector('#dock [data-action=\"soOpen\"]')")
        if so:
            await pg.evaluate("launch(Date.now())")
        else:
            await pg.click('#dock [data-action="chrono"][data-a="start"]')
        t3=await pg.evaluate("race().chrono.startedAt"); off=await pg.evaluate(f"race().offsets['{ids[1]}']")
        for i,E in enumerate([off+50, off+101, off+153]):
            await pg.evaluate(f"window.__t={t3}+{E}*1000"); await pg.evaluate(f"lapMark('{ids[1]}')")
        R['9 départ différé : décalage, tours (individuels)']=[off, await pg.evaluate(f"psgRows(cls().students.find(x=>x.id==='{ids[1]}'),0).map(q=>[q.cum,q.t,q.dt])")]
        # 10. Archivage et historique
        await pg.evaluate("S.currentCourseId='cR'; S.history=S.history.filter(h=>h.courseId!=='cR'); archive()")
        R['10 archive A (passages)']=await pg.evaluate(f"(S.history.find(h=>h.courseId==='cR').results.find(r=>r.sid==='{ids[0]}')||{{}}).psg")
        await pg.evaluate("go('bilans','historique'); ui.histOpen=S.history.find(h=>h.courseId==='cR').id; renderHistorique()"); await pg.wait_for_timeout(150)
        R['10b historique : colonne passages']=await pg.evaluate("[...document.querySelectorAll('th')].some(t=>t.textContent.includes('Passages chronométrés'))")
        # 11. Effacer la course garde contrats et attendus
        await pg.evaluate(f"S.currentCourseId='cR'; ctRace().att.c={{min:80,max:90}}; ctRace().cv['{ids[0]}']={{st:'valide',v:[86]}}; persist(); go('course')"); await pg.wait_for_timeout(100)
        await pg.click('[data-action="newRace"]'); await pg.wait_for_timeout(100); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(100)
        R['11 effacer la course : journal vide, attendus et validation gardés']=await pg.evaluate(f"[Object.keys(race().ev||{{}}).length, JSON.stringify(race().att), race().cv['{ids[0]}'] && race().cv['{ids[0]}'].st, race().targets['{ids[0]}']]")
        # 12. Performance d'un appui (20 coureurs, 300 passages déjà enregistrés)
        perf=await pg.evaluate("""(()=>{ cls().students.forEach(s=>{s.runs=true; s.vma=s.vma||11;}); go('course'); const c=race().chrono; c.status='running'; c.startedAt=Date.now()-100000; c.acc=0; race().evRun=c.startedAt;
           const L=cls().students; L.forEach(s=>{for(let i=0;i<15;i++) evRecord(s.id,0,1);}); S.settings.cmode='exp'; render();
           const t=[]; for(let i=0;i<20;i++){ const a=performance.now(); addPlot(L[i%L.length].id,0,1); t.push(performance.now()-a);} t.sort((x,y)=>x-y); return {mediane_ms:+t[10].toFixed(2), max_ms:+t[19].toFixed(2)}; })()""")
        R['12 durée d un appui (mode expert)']=perf
        R['erreurs JS']=errs
        await b.close()
try:
    asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
