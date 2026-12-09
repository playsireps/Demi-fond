import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8788/index.html"); await pg.wait_for_timeout(1500)
        # Enseignant
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('uni','ressources')"); await pg.wait_for_timeout(200)
        R['1 Ressources (enseignant)']=await pg.evaluate("[...document.querySelectorAll('.uni-ref .pm-btn')].map(b=>b.innerText.split('\\n')[0])")
        await pg.click('.uni-ref [data-action="tCalc"][data-k="vma"]'); await pg.wait_for_timeout(200)
        R['1b ouvre le calculateur commun']=await pg.evaluate("[ui.view, TB().tab, (document.querySelector('#main .btn-row button')||{}).innerText, document.getElementById('tb-main').textContent]")
        await pg.click('#main .btn-row button'); await pg.wait_for_timeout(150)
        R['1c retour']=await pg.evaluate("[ui.view, ui.sub]")
        await pg.evaluate("go('projet','contrats')"); await pg.wait_for_timeout(150)
        R['2 onglets Les contrats']=await pg.evaluate("[...document.querySelectorAll('.tabs .tab')].map(t=>t.innerText)")
        for sub in ['calcul','table']:
            await pg.evaluate(f"go('projet','{sub}')"); await pg.wait_for_timeout(100)
            R[f'3 ancienne adresse projet/{sub}']=await pg.evaluate("[ui.view, TB().tab]")
        await pg.evaluate("ui.ckTab='avant'; go('home')"); await pg.wait_for_timeout(150)
        R['4 cockpit : liens Ressources']=await pg.evaluate("[...document.querySelectorAll('.uni-card')].pop().innerText.split('\\n').filter(Boolean)")
        await pg.evaluate("go('menu')"); await pg.wait_for_timeout(150)
        R['5 ancien menu : mentions calculateur / table']=await pg.evaluate("[document.querySelector('#main').innerText.includes('table % VMA'), document.querySelector('#main').innerText.includes('Calculateur d\\'allure ·')]")
        await pg.click('#main [data-view="cartesProf"]'); await pg.wait_for_timeout(150)
        R['5b carte Outils pour les élèves']=await pg.evaluate("ui.view")
        R['6 % VMA proposé à la création des séries (table conservée)']=await pg.evaluate("[S.settings.pctTable.length, Math.round(pctFor(6)), Math.round(pctFor(20))]")
        # Élève
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto("http://localhost:8788/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); ui.boxFrom='home'; go('boite')"); await pg2.wait_for_timeout(200)
        R['7 boîte à outils élève : calculateurs']=await pg2.evaluate("[...document.querySelectorAll('.tb-cat')][0].innerText.split('\\n').filter(Boolean)")
        R['7b « de la classe » ou « Table % VMA » présents ?']=await pg2.evaluate("[document.body.innerText.includes('Calculateur de la classe'), document.body.innerText.includes('Table % VMA')]")
        await pg2.evaluate("S.tabletSel=null; ui.pjMe=cls().students[0].id; go('epsAvant')"); await pg2.wait_for_timeout(250)
        btn=await pg2.evaluate("!!document.querySelector('[data-action=\"tCalc\"][data-from=\"epsAvant\"]')")
        R['8 Avant : bouton calculateur']=btn
        if btn:
            await pg2.click('[data-action="tCalc"][data-from="epsAvant"]'); await pg2.wait_for_timeout(200)
            R['8b ouvre / retour']=[await pg2.evaluate("[ui.view, TB().tab]")]
            await pg2.click('#main .btn-row button'); await pg2.wait_for_timeout(150)
            R['8b ouvre / retour'].append(await pg2.evaluate("ui.view"))
        await pg2.evaluate("ui.view='outilsEl'; ui.sub='table'; render()"); await pg2.wait_for_timeout(150)
        R['9 ancienne vue élève outilsEl (état mémorisé)']=await pg2.evaluate("ui.view")
        R['erreurs JS']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
