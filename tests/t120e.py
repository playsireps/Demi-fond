import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        ctx=await b.new_context(viewport={"width":1024,"height":1300}); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        # 1 deux classes indépendantes
        await pg.evaluate("const A=cls(); S.settings.plotDist=50; cyclePlan()[0].title='Séquence A'; const k={id:uid(),name:'2nde 4',students:[{id:uid(),prenom:'Ana',nom:'B',vma:12}],races:{}}; S.classes.push(k); S.currentClassId=k.id; persist()")
        R['1a nouvelle classe']=await pg.evaluate("[S.settings.plotDist, cyclePlan()[0].title, cyclePlan().length, S.settings.courses.length]")
        await pg.evaluate("S.settings.plotDist=40; S.settings.trackLen=300; cyclePlan()[0].title='Séquence B'; persist()")
        await pg.evaluate("S.currentClassId=S.classes[0].id")
        R['1b classe A inchangée']=await pg.evaluate("[S.settings.plotDist, S.settings.trackLen, cyclePlan()[0].title]")
        await pg.reload(); await pg.wait_for_timeout(1500)
        R['1c après rechargement']=await pg.evaluate("S.classes.map(k=>[k.name,k.settings.plotDist,k.settings.trackLen,k.settings.cycle.plan[0].title])")
        R['1d sauvegarde sans réglages globaux']=await pg.evaluate("!('settings' in JSON.parse(localStorage.getItem(LS_KEY)))")
        # 2 copie des réglages
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentClassId=S.classes[1].id; ui.clsMan=true; go('home')"); await pg.wait_for_timeout(200)
        await pg.select_option('#setFrom', await pg.evaluate("S.classes[0].id")); await pg.click('[data-action=setCopy]'); await pg.click('[data-action=modalOk]'); await pg.wait_for_timeout(200)
        R['2 copie A → B']=await pg.evaluate("[S.settings.plotDist, cyclePlan()[0].title, S.classes[0].settings!==S.classes[1].settings]")
        # 3 anciennes données (réglages communs)
        await pg.evaluate("const o=JSON.parse(localStorage.getItem(LS_KEY)); o.settings=JSON.parse(JSON.stringify(o.classes[0].settings)); o.settings.plotDist=33; o.classes.forEach(k=>delete k.settings); o.savedAt=Date.now()+5000; localStorage.setItem(LS_KEY,JSON.stringify(o))")
        await pg.reload(); await pg.wait_for_timeout(1500)
        R['3 migration anciennes données']=await pg.evaluate("S.classes.map(k=>k.settings&&k.settings.plotDist)")
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentClassId=S.classes[0].id; persist()")
        # 4 balise
        await pg.evaluate("S.currentCourseId=S.settings.courses[0].id; go('prep','courses')"); await pg.wait_for_timeout(200)
        R['4a avant']=await pg.evaluate("[course().periods.map(p=>p.dur), course().rest]")
        await pg.click('[data-action=courseType][data-v=bal]'); await pg.wait_for_timeout(200)
        R['4b balise']=await pg.evaluate("[course().periods.length, course().periods[0].dur, course().rest, course().balT]")
        await pg.fill('#balT','30'); await pg.dispatch_event('#balT','change'); await pg.wait_for_timeout(200)
        R['4c signal 30 s']=await pg.evaluate("[course().periods.length, course().periods[0].dur]")
        await pg.fill('#balT','60'); await pg.dispatch_event('#balT','change'); await pg.wait_for_timeout(150)
        await pg.fill('#balTot','10'); await pg.dispatch_event('#balTot','change'); await pg.wait_for_timeout(200)
        R['4d durée 10 min']=await pg.evaluate("[course().periods.length, (document.querySelector('label[for=balTot]')||{}).innerText]")
        R['4e plus de case pénalités par course']=await pg.evaluate("[!document.querySelector('[data-copt=pens]'), /mêmes pour les trois modes/.test(document.querySelector('#main').innerText)]")
        # 5 tuiles de balise
        await pg.evaluate("ui.animer=true; go('course')"); await pg.wait_for_timeout(300)
        R['5 tuile balise']=await pg.evaluate("[document.querySelectorAll('.bal-tile').length, document.querySelectorAll('#tiles .st-count').length, document.querySelectorAll('#tiles .st-lap,#tiles .st-plot,#tiles .st-souc').length, document.querySelectorAll('#tiles [data-action=bal]').length>0, document.querySelectorAll('#tiles [data-action=flag]').length>0]")
        sid=await pg.evaluate("runners()[0].id")
        await pg.click(f'#tile-{sid} [data-action=bal][data-f=ba]'); await pg.wait_for_timeout(150)
        R['5b +1 avance']=await pg.evaluate(f"[flagsOf('{sid}',entryPeriod()).ba, document.querySelector('#tile-{sid} [data-f=ba]').innerText]")
        await pg.evaluate("document.body.classList.add('animer'); render()"); await pg.wait_for_timeout(200)
        await pg.screenshot(path="/tmp/bal120.png")
        # retour au temps : séries d'origine
        await pg.evaluate("go('prep','courses')"); await pg.wait_for_timeout(150)
        await pg.evaluate("document.body.classList.remove('animer')")
        await pg.click('[data-action=courseType][data-v=time]'); await pg.wait_for_timeout(200)
        R['6 retour durée fixe']=await pg.evaluate("[course().periods.map(p=>p.dur), course().rest]")
        # 7 distance : pénalités présentes
        await pg.evaluate("S.currentCourseId=S.settings.courses.find(c=>c.type==='dist').id; ui.animer=true; go('course')"); await pg.wait_for_timeout(250)
        R['7 pénalités course distance']=await pg.evaluate("document.querySelectorAll('#main [data-action=flag]').length")
        # 8 tablette élève : réglages reçus dans la classe reçue
        await pg.evaluate("S.currentClassId=S.classes[0].id; S.settings.plotDist=45")
        pk=await pg.evaluate("JSON.stringify(seancePacket())")
        ctx2=await b.new_context(); pg2=await ctx2.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1500)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; const before=cls().id; applySeance({pk}); persist(); window.__b=before")
        R['8 élève']=await pg2.evaluate("[S.settings.plotDist, cls().name, (S.classes.find(k=>k.id===window.__b)||{settings:{}}).settings.plotDist]")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
