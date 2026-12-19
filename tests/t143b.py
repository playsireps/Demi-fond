import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); persist(); go('prep','eleves')"); await pg.wait_for_timeout(400)
        R['Mes élèves : onglets']=await pg.evaluate("[...document.querySelectorAll('.tabs [role=tab], .tabs button')].map(x=>x.innerText)")
        R['présentation des classes retirée']=await pg.evaluate("!document.querySelector('.classlist')")
        R['console : boutons de classe']=await pg.evaluate("[...document.querySelectorAll('.stu-console .stu-cls button')].map(x=>x.innerText)")
        h0=await pg.evaluate("[...document.querySelectorAll('.stu-t thead th')].length")
        await pg.click("[data-action=stoOpt][data-k=info]"); await pg.wait_for_timeout(250)
        h1=await pg.evaluate("[...document.querySelectorAll('.stu-t thead th')].length")
        await pg.click("[data-action=stuAll]"); await pg.wait_for_timeout(300)
        h2=await pg.evaluate("[...document.querySelectorAll('.stu-t thead th')].map(x=>(x.childNodes[0]?x.childNodes[0].textContent:'').trim()).filter(Boolean)")
        R['colonnes : normal / sans infos / relecture']=[h0,h1,len(h2)]
        R['relecture : colonnes']=h2
        await pg.click("[data-action=stuAll]"); await pg.wait_for_timeout(250)
        await pg.click("[data-action=stoOpt][data-k=info]"); await pg.wait_for_timeout(250)
        await pg.evaluate("ui.stuAll=true; render()"); await pg.wait_for_timeout(200)
        R['nom et prénom figés']=await pg.evaluate("""(()=>{const w=document.querySelector('.stu-t').closest('.tablewrap'); const n=()=>[document.querySelector('.stu-t tbody td.stk1').getBoundingClientRect().left, document.querySelector('.stu-t tbody td.stk2').getBoundingClientRect().left]; const a=n(); w.scrollLeft=600; const b=n(); return {avant:a.map(Math.round), après_défilement:b.map(Math.round), défilé:w.scrollLeft}})()""")
        await pg.screenshot(path="/tmp/t143_eleves.png")
        # Leçons
        await pg.click("#profNav [data-key=lecons], #profNav .pn:nth-child(3)"); await pg.wait_for_timeout(400)
        R['Leçons : écran']=await pg.evaluate("[ui.view, ui.sub, (document.querySelector('#main section h2')||{}).innerText, [...document.querySelectorAll('.tabs button')].map(x=>x.innerText)]")
        await pg.click("[data-action=lecNew]"); await pg.wait_for_timeout(300)
        i=await pg.evaluate("leconIdx()")
        c1=await pg.evaluate("S.settings.courses[0].id")
        await pg.evaluate(f"const p=cyclePlan()[{i}]; if(!W_().list.length){{W_().list.push(Object.assign({{}},WU_SUGG[0],{{id:'w1'}}));}} p.title='Endurance et balise'; p.items=['warm:'+W_().list[0].id,'course:{c1}','test:cooper']; p.pil=CY().piliers.slice(0,2).map(x=>x.id); persist(); render()"); await pg.wait_for_timeout(300)
        R['leçon : carte + réglages']=await pg.evaluate("[!!document.querySelector('.prog-card'), [...document.querySelectorAll('.lec-step b')].map(x=>x.innerText), document.querySelector('.lec-seq').innerText.slice(0,80)]")
        R['leçon hors séquence']=await pg.evaluate(f"[cyclePlan()[{i}].hors, ![...document.querySelectorAll('#main')].length]")
        await pg.click(".lec-step:nth-of-type(2) button, .lec-rec .lec-step >> nth=1 >> button"); await pg.wait_for_timeout(300)
        R['courses de la leçon']=await pg.evaluate("[ui.sub, !!document.querySelector('.lec-ban'), [...document.querySelectorAll('.course-picker .lp-course')].map(x=>x.innerText.split('\\n')[0]), (document.querySelector('[data-action=allCourses]')||{}).innerText]")
        await pg.click("[data-action=allCourses]"); await pg.wait_for_timeout(300)
        R['toutes les courses']=await pg.evaluate("document.querySelectorAll('.course-picker .lp-course').length")
        await pg.click("[data-action=allCourses]"); await pg.wait_for_timeout(200)
        for sb in ['warm','obs']:
            await pg.evaluate(f"go('prep','{sb}')"); await pg.wait_for_timeout(300)
            R['onglet '+sb]=await pg.evaluate("[(document.querySelector('.sect-head h2')||{}).innerText, !!document.querySelector('.lec-ban'), (document.querySelector('.tabs button[aria-selected=true], .tabs .on')||{}).innerText]")
        await pg.evaluate("go('prep','lecon')"); await pg.wait_for_timeout(300)
        await pg.select_option("#lecPos","new"); await pg.click("[data-action=lecSave]"); await pg.wait_for_timeout(300)
        R['enregistrée dans la séquence']=await pg.evaluate("(()=>{const i=leconIdx(),p=cyclePlan()[i];return [i+1, cyclePlan().length, !!p.hors, document.querySelector('.lec-seq').innerText.slice(0,60)]})()")
        await pg.evaluate("go('prep','prog')"); await pg.wait_for_timeout(300)
        R['séquence : la leçon y figure']=await pg.evaluate("[...document.querySelectorAll('.prog-card input[data-pg=title]')].some(x=>x.value==='Endurance et balise')")
        await pg.screenshot(path="/tmp/t143_lecon.png")
        # Chrono
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(400)
        R['chrono : leçon du jour']=await pg.evaluate("[...document.querySelectorAll('.lec-chr .lec-prog li')].map(x=>x.innerText.slice(0,60))")
        R['chrono : piliers']=await pg.evaluate("[...document.querySelectorAll('.lec-chr .chip.pil')].map(x=>x.innerText)")
        await pg.screenshot(path="/tmp/t143_chrono.png")
        await pg.evaluate("ui.animer=true; render()"); await pg.wait_for_timeout(400)
        R['Animer : bandeau']=await pg.evaluate("(e=>e?[getComputedStyle(e).display, e.innerText]:null)(document.querySelector('.lec-strip'))")
        await pg.evaluate("animShow().pil=false; render()"); await pg.wait_for_timeout(300)
        R['Animer : sans piliers']=await pg.evaluate("document.querySelector('.lec-strip').innerText")
        await pg.screenshot(path="/tmp/t143_animer.png")
        await pg.evaluate("animShow().pil=true; ui.animer=false; render()")
        # QR : piliers partagés
        R['QR : piliers et programme']=await pg.evaluate("(()=>{const k=seancePacket(''); return [ (k.pil||k.st&&k.st.pil||[]).length, k.sd && k.sd.it]})()")
        # Carnet
        await pg.evaluate("go('carnetcfg','carnet')"); await pg.wait_for_timeout(400)
        R['carnet : en-tête et parties']=await pg.evaluate("[(document.querySelector('.sect-head h2')||{}).innerText, [...document.querySelectorAll('.cn-part')].map(x=>x.childNodes[0].textContent.trim()), !!document.querySelector('.cn-pv'), [...document.querySelectorAll('#main > *')].findIndex(x=>x.classList&&x.classList.contains('cn-part'))]")
        R['nav active']=await pg.evaluate("(document.querySelector('#profNav [aria-current=page]')||{}).innerText")
        # Bilans : chaque course de la leçon a sa synthèse
        out=[]
        for idx,ty in [(0,'bal'),(1,'time'),(2,'dist')]:
            await pg.evaluate(f"const c=S.settings.courses[{idx}]; if('{ty}'==='bal'){{c.type='time';c.bal=true;c.balT=60;balSeries(c,360);}} S.currentCourseId=c.id; go('bilans','synthese')"); await pg.wait_for_timeout(400)
            out.append(await pg.evaluate("[course().name, course().type, isBal(), isDist(), [...document.querySelectorAll('#main h2')].map(x=>x.innerText).filter(t=>/Résultats|Classement|résultats/i.test(t)).slice(0,2), [...document.querySelectorAll('.tiles .tile .k')].map(x=>x.innerText).slice(0,5)]"))
        R['synthèses par type']=out
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
