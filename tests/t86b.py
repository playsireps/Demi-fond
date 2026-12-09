import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8786/index.html"); await pg.wait_for_timeout(1500)
        ids=await pg.evaluate("""(()=>{ window.__t=Date.now(); Date.now=()=>window.__t; closeModal(); S.role='prof'; ui.unlocked=true; S.settings.countdown=false; S.settings.plotDist=100; S.settings.gridView='tiles';
          S.settings.courses.push({id:'cX',name:'Saisie',type:'time',periods:[{dur:240,pct:85}],rest:0}); S.currentCourseId='cX';
          const L=cls().students; L.forEach((s,i)=>s.runs=i<3); L.slice(0,3).forEach(s=>s.vma=12); persist(); go('course'); return L.slice(0,3).map(s=>s.id);})()""")
        await pg.click('#dock [data-action="chrono"][data-a="start"]'); t0=await pg.evaluate("race().chrono.startedAt")
        async def tap(i,t):
            await pg.evaluate(f"window.__t={t0}+{t}*1000"); await pg.click(f"#tile-{ids[i]} .st-main"); await pg.wait_for_timeout(20)
        # élève 0 : rattrapage (plot de 105 s oublié, deux appuis à 140 s)
        for t in [35,70,140,140.3,175,210]: await tap(0,t)
        # élève 1 : double appui accidentel à 105 s
        for t in [35,70,105,105.4,140,175]: await tap(1,t)
        # élève 2 : régulier
        for t in [35,70,105,140,175,210]: await tap(2,t)
        f=lambda i: f"psgRows(cls().students.find(x=>x.id==='{ids[i]}'),0).map(q=>[q.cum,q.t,q.dt,q.v!=null?+q.v.toFixed(1):null,q.fx||''])"
        R['rattrapage (distance, t, intermédiaire, km/h, remarque)']=await pg.evaluate(f(0))
        R['double appui']=await pg.evaluate(f(1))
        await pg.evaluate("go('bilans','passages')"); await pg.click(f'[data-action="psgSel"][data-sid="{ids[1]}"]'); await pg.wait_for_timeout(150)
        R['double appui : remarque affichée']=await pg.evaluate("[...document.querySelectorAll('.psg-t tbody tr')].map(tr=>tr.lastElementChild.previousElementSibling.innerText).filter(Boolean)")
        await pg.click(f'[data-action="psgDel"][data-sid="{ids[1]}"][data-i="3"]'); await pg.wait_for_timeout(100); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(100)
        R['double appui annulé → compteur et intermédiaires']=await pg.evaluate(f"[countsOf('{ids[1]}')[0], psgRows(cls().students.find(x=>x.id==='{ids[1]}'),0).map(q=>q.dt)]")
        await pg.evaluate(f"window.__t={t0}+250*1000; tick()")
        await pg.evaluate("S.history=S.history.filter(h=>h.courseId!=='cX'); S.currentCourseId='cX'; archive()")
        R['archive élève régulier']=await pg.evaluate(f"(S.history.find(h=>h.courseId==='cX').results.find(r=>r.sid==='{ids[2]}')||{{}}).psg")
        R['erreurs JS']=errs; await b.close()
try:
    asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
