import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":768,"height":1024}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8789/index.html"); await pg.wait_for_timeout(2500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('params','app')"); await pg.wait_for_timeout(200)
        await pg.click('[data-view="diag"]'); await pg.wait_for_timeout(200)
        R['1 écran']=await pg.evaluate("[ui.view, document.querySelectorAll('.val-row').length, document.querySelector('#main h2').innerText]")
        before=await pg.evaluate("localStorage.getItem('demifond-eps-v1').length")
        await pg.click('[data-action="valRun"]')
        for i in range(60):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("!ui.diagBusy && !!ui.diag"): break
        R['2 résultats']=await pg.evaluate("ui.diag.map(r=>r.st+' · '+r.l+' : '+r.d.slice(0,110))")
        R['2b vue revenue sur diag']=await pg.evaluate("[ui.view, !!document.querySelector('.val-list')]")
        await pg.click('[data-action="valSet"][data-id="m4"][data-v="ko"]'); await pg.wait_for_timeout(100)
        await pg.fill('[data-valn="m4"]','seule la page 1 visible'); await pg.dispatch_event('[data-valn="m4"]','change'); await pg.wait_for_timeout(100)
        rep=await pg.evaluate("valReport()")
        R['3 rapport']=[l for l in rep.split('\n') if 'Fiche du cycle' in l or 'VÉRIF' in l or l.startswith('Version')]
        R['3b aucun nom d’élève de la classe dans le rapport']=await pg.evaluate("!cls().students.some(s=>valReport().includes(s.nom) && s.nom.length>3)")
        await pg.click('[data-action="valPdf"]'); await pg.wait_for_timeout(400)
        R['4 fiche test ouverte']=await pg.evaluate("[!!document.querySelector('#pdfView iframe'), document.querySelector('#pdfView b').innerText]")
        await pg.click('[data-action="pdfClose"]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action="valCopy"]'); await pg.wait_for_timeout(200)
        await pg.click('[data-action="valBeep"]'); await pg.wait_for_timeout(200)
        # données de la classe inchangées (hors horodatage)
        R['5 données classe intactes']=await pg.evaluate(f"Math.abs(localStorage.getItem('demifond-eps-v1').length-{before})<200")
        # tablette élève via À propos
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto("http://localhost:8789/index.html"); await pg2.wait_for_timeout(1500)
        await pg2.evaluate("closeModal(); S.role='eleve'; persist(); go('home'); showAbout()"); await pg2.wait_for_timeout(200)
        await pg2.click('[data-action="valGo"]'); await pg2.wait_for_timeout(200)
        await pg2.click('[data-action="valRun"]')
        for i in range(60):
            await pg2.wait_for_timeout(500)
            if await pg2.evaluate("!ui.diagBusy && !!ui.diag"): break
        R['6 élève']=await pg2.evaluate("[ui.view, ui.diag.filter(r=>r.st==='ko').map(r=>r.l), (ui.diag.find(r=>r.id==='perf')||{}).d]")
        R['6b grille partagée (clé séparée)']=await pg2.evaluate("valStore().m.m4")
        R['erreurs']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
