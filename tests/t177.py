import asyncio,json,sys,base64
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
SETUP="""closeModal(); S.role='prof'; ui.unlocked=true; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); ctRace().att.c={min:85,max:85};
S.settings.courses.slice(1).forEach(x=>{const r=(cls().races||{})[x.id]; if(r){r.counts={}; r.flags={}; r.chrono.status='idle'; r.chrono.acc=0;}});
const k=cls(); while(k.students.length<8){const i=k.students.length; k.students.push({id:'x'+i,nom:'Test'+i,prenom:'Élève'+i,vma:12,runs:true});} k.students=k.students.slice(0,8); k.students.forEach(s=>{s.runs=true;s.stat='';});
const r=race(); r.counts={}; r.flags={}; r.chrono.status='done'; r.chrono.acc=360000; const L=runners(); bumpBal(L[0].id,0,'ba',1); bumpBal(L[0].id,3,'br',1); bumpBal(L[0].id,3,'br',1); toggleFlag(L[0].id,4,'a'); bumpBal(L[1].id,2,'ba',1); S.settings.scoring.balP=1; S.settings.scoring.balPen=false; persist();"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1000)
        await pg.evaluate(SETUP+"go('bilans','synthese')"); await pg.wait_for_timeout(500)
        R['séries']=await pg.evaluate("P().length")
        R['éval L0, L1, L2']=await pg.evaluate("runners().slice(0,3).map(s=>{const e=evalCurrent(s); return [s.prenom, 'VMA '+s.vma, e.bal.ok+'/'+e.bal.n, 'pts '+e.points, 'perdus '+e.lost, 'contrats '+e.ok+'/'+e.near+'/'+(e.withT-e.ok-e.near), 'm '+e.meters, 'km/h '+e.kmh.toFixed(2), 'm/min '+e.mmin, 'séries '+e.perP.map(p=>p.m).join(',')]})")
        R['synthèse lignes']=await pg.evaluate("[...[...document.querySelectorAll('#main table')].pop().querySelectorAll('tbody tr')].slice(0,3).map(r=>r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '))")
        R['tuile points']=await pg.evaluate("[...document.querySelectorAll('.tiles .tile')].pop().innerText.replace(/\\n/g,' | ')")
        await pg.screenshot(path="/tmp/t174_synth.png", full_page=False)
        await pg.evaluate("S.settings.scoring.balPen=true; persist(); render()"); await pg.wait_for_timeout(300)
        R['avec pénalités en plus']=await pg.evaluate("runners().slice(0,2).map(s=>{const e=evalCurrent(s); return ['pts '+e.points, 'perdus '+e.lost, 'pen '+e.pen]})")
        await pg.evaluate("S.settings.scoring.balPen=false; S.settings.scoring.balP=2; persist(); go('bilans','seance')"); await pg.wait_for_timeout(500)
        T="[...document.querySelectorAll('#main section')].find(x=>/Cumul par élève/.test(x.innerText)).querySelector('table')"
        R['cumul en-têtes']=await pg.evaluate("[..."+T+".querySelectorAll('thead th')].map(x=>x.innerText.split('\\n')[0])")
        R['cumul lignes']=await pg.evaluate("[..."+T+".querySelectorAll('tbody tr')].filter(r=>/Léo|Sarah/.test(r.innerText)).map(r=>r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '))")
        await pg.evaluate("S.settings.courses.slice(1).forEach(x=>{const r=cls().races[x.id]; if(r){r.counts={}; r.flags={}; r.dist={}; r.times={};}}); persist(); render()"); await pg.wait_for_timeout(300)
        R['cumul balise seule']=await pg.evaluate("[..."+T+".querySelectorAll('tbody tr')].filter(r=>/Léo/.test(r.innerText)).map(r=>r.innerText.replace(/\\t/g,' | ').replace(/\\n/g,' '))")
        await pg.evaluate("go('prep','points')"); await pg.wait_for_timeout(300)
        await pg.fill("#balP","3"); await pg.press("#balP","Tab"); await pg.wait_for_timeout(200)
        R['réglage balP']=await pg.evaluate("[S.settings.scoring.balP, !!document.querySelector('#balPen')]")
        data=await pg.evaluate("""(async()=>{const bl=buildResultsPdf(); if(!bl) return ''; const buf=await bl.arrayBuffer(); let s=''; const u=new Uint8Array(buf); for(let i=0;i<u.length;i++) s+=String.fromCharCode(u[i]); return btoa(s);})()""")
        open('/tmp/t174.pdf','wb').write(base64.b64decode(data)); R['pdf']=len(data)
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
