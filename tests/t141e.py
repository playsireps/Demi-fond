import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
SETUP="""closeModal(); S.role='prof'; ui.unlocked=true; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); ctRace().att.c={min:85,max:85};
const k=cls(); while(k.students.length<NB){const i=k.students.length; k.students.push({id:'x'+i,nom:'Test'+i,prenom:'Élève'+i,vma:12,runs:true,sexe:'F'});} k.students=k.students.slice(0,NB); persist();"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for (w,h) in [(1024,768),(390,844),(1366,1024)]:
            for nb in [6,12,20,30]:
                for an in [False,True]:
                    pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
                    await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(900)
                    await pg.evaluate(SETUP.replace('NB',str(nb))+f"ui.animer={'true' if an else 'false'}; ui.animer=true; go('course')"); await pg.wait_for_timeout(500)
                    r=await pg.evaluate("""(()=>{const box=document.querySelector('#tiles'); const T=[...document.querySelectorAll('.bal-tile')]; const over=T.some(t=>{const q=t.getBoundingClientRect();return [...t.querySelectorAll('*')].some(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>q.right+1||r.bottom>q.bottom+1||r.top<q.top-1)})}); const last=T[T.length-1].getBoundingClientRect(); const nameVis=T.every(t=>{const n=t.querySelector('.st-name').getBoundingClientRect(),q=t.getBoundingClientRect();return n.top>=q.top-1&&n.bottom<=q.bottom+1}); return {taille:box.dataset.size, h:Math.round(T[0].getBoundingClientRect().height), cols:box.style.gridTemplateColumns.replace('repeat(','').split(',')[0], debord:over, prenoms:nameVis, tout_visible:last.bottom<=innerHeight}})()""")
                    R[f'{w}x{h} {nb} élèves {"Animer" if an else "normal"}']=r
                    if (w,nb,an) in [(1024,20,True),(1024,30,True),(390,20,False)]:
                        await pg.screenshot(path=f"/tmp/t141_{w}_{nb}_{an}.png")
                    await pg.close()
        # résultats
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(900)
        await pg.evaluate(SETUP.replace('NB','20')+"""const r=race(); r.chrono.status='paused'; r.chrono.acc=400; const s0=runners()[0].id, s1=runners()[1].id; bumpBal(s0,0,'ba',1); bumpBal(s0,3,'br',1); bumpBal(s0,3,'br',1); toggleFlag(s0,4,'a'); bumpBal(s1,2,'ba',1); persist(); go('bilans','synthese')""")
        await pg.wait_for_timeout(500)
        R['synthèse : tuiles']=await pg.evaluate("[...document.querySelectorAll('.tiles .tile')].map(t=>t.innerText.replace(/\\n/g,' | '))")
        R['synthèse : en-têtes']=await pg.evaluate("[...document.querySelectorAll('#main table')].pop().querySelectorAll('thead th').length")
        R['synthèse : 2 premiers']=await pg.evaluate("[...[...document.querySelectorAll('#main table')].pop().querySelectorAll('tbody tr')].filter(r=>/Léo|Sarah/.test(r.innerText)).map(r=>r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '))")
        await pg.screenshot(path="/tmp/t141_synth.png", full_page=True)
        R['export']=await pg.evaluate("synthRows().slice(0,2).map(r=>r.join(' ; '))")
        await pg.evaluate("go('bilans','seance')"); await pg.wait_for_timeout(500)
        R['toutes les courses']=await pg.evaluate("(r=>r?r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '):null)([...document.querySelectorAll('#main table')].find(t=>/total points/i.test(t.querySelector('thead').innerText)).querySelector('tbody tr'))")
        R['données des élèves']=await pg.evaluate("(r=>r?r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '):null)(document.querySelector('.el-data tbody tr'))")
        R['course saisie']=await pg.evaluate("hasData(cls(), S.settings.courses[0].id)")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
