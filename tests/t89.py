import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8789/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('prep','courses')"); await pg.wait_for_timeout(200)
        R['1 table % VMA dans Courses & séries']=await pg.evaluate("[!!document.querySelector('#pctTable'), document.querySelector('#pctTable').open, document.querySelectorAll('#pctTable [data-pt]').length]")
        await pg.click('#pctTable summary'); await pg.wait_for_timeout(100)
        before=await pg.evaluate("Math.round(pctFor(6))")
        await pg.fill('#ptp-1','95'); await pg.dispatch_event('#ptp-1','change'); await pg.wait_for_timeout(150)
        R['1b modification réelle (ligne 2 → 95 %)']=await pg.evaluate(f"[{before}, S.settings.pctTable[1], document.querySelector('#pctTable').open]")
        await pg.click('#pctTable [data-action="addPt"]'); await pg.wait_for_timeout(100)
        n=await pg.evaluate("S.settings.pctTable.length")
        await pg.click('#pctTable [data-action="resetPt"]'); await pg.wait_for_timeout(100)
        R['1c ajouter une ligne puis valeurs par défaut']=[n, await pg.evaluate("S.settings.pctTable.length"), await pg.evaluate("S.settings.pctTable[1]")]
        await pg.evaluate("go('prep','piste')"); await pg.wait_for_timeout(100)
        R['1d absente des autres onglets']=await pg.evaluate("!document.querySelector('#pctTable')")
        # 2. Projet de l'élève dans le carnet
        await pg.evaluate("go('projet','contrats')"); await pg.wait_for_timeout(100)
        R['2 onglets Les contrats']=await pg.evaluate("[...document.querySelectorAll('.tabs .tab')].map(t=>t.innerText)")
        await pg.evaluate("go('projet','eleve')"); await pg.wait_for_timeout(150)
        R['2b ancienne adresse projet/eleve']=await pg.evaluate("[ui.view, ui.sub, [...document.querySelectorAll('#main h2')].map(h=>h.innerText)]")
        R['2c onglets Mes élèves']=await pg.evaluate("[...document.querySelectorAll('.tabs .tab')].map(t=>t.innerText)")
        await pg.click('input[data-pj="strat"]'); await pg.wait_for_timeout(150)
        R['2d cocher « stratégie » depuis le carnet']=await pg.evaluate("[PJ().strat, ui.view, !!document.querySelector('input[data-pj=\"strat\"]:checked')]")
        # tablette élève : le projet est bien demandé
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto("http://localhost:8789/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); S.tabletSel=null; ui.pjMe=cls().students[0].id; ui.view='projetEl'; renderPjEleve()"); await pg2.wait_for_timeout(200)
        R['3 élève : stratégie demandée']=await pg2.evaluate("[PJ().strat, !!document.querySelector('[data-action=\"pjSave\"]')]")
        R['erreurs JS']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
