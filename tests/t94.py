import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8790/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('uni','contrats')"); await pg.wait_for_timeout(200)
        R['1 univers Contrats']=await pg.evaluate("[...document.querySelectorAll('#main [data-action=\"go\"]')].map(b=>b.innerText.split('\\n')[0]).filter(t=>/Contrat|Pilotage/.test(t))")
        for sub in ['pilotage','contrats']:
            await pg.evaluate(f"go('projet','{sub}')"); await pg.wait_for_timeout(200)
            R['2 '+sub]=await pg.evaluate("({sub:ui.sub, tabs:[...document.querySelectorAll('.tabs [role=tab], .tabs button')].map(b=>b.innerText), att:!!document.querySelector('#ctAtt'), pil:!!document.querySelector('#ctPil'), obj:!!document.querySelector('#ctObj'), forme:!!document.querySelector('[data-action=\"formeOpen\"]'), bulk:!!document.querySelector('#bulkPct, #bulkPl'), heads:document.querySelectorAll('#main .sect-head, #main h1').length, nav:document.querySelectorAll('.ct-nav a').length, dock:getComputedStyle(document.querySelector('#dock')||document.body).display})")
        sid=await pg.evaluate("cls().students[0].id")
        await pg.click(f'[data-action="ctDet"][data-sid="{sid}"]'); await pg.wait_for_timeout(200)
        R['3 analyse ouverte, écran complet']=await pg.evaluate("[!!document.querySelector('.ct-det'), !!document.querySelector('#ctObj'), !!document.querySelector('#ctAtt')]")
        await pg.fill('input[data-att="c"][data-k="min"]','80'); await pg.dispatch_event('input[data-att="c"][data-k="min"]','change'); await pg.wait_for_timeout(200)
        R['4 attendu classe saisi']=await pg.evaluate("[JSON.stringify(ctRace().att.c), !!document.querySelector('#ctObj')]")
        btn=await pg.query_selector('[data-action="ctOpen"]')
        if btn:
            await btn.click(); await pg.wait_for_timeout(200)
            R['5 détail contrat ouvert']=await pg.evaluate("[!!document.querySelector('#ctAtt'), document.querySelectorAll('.ct-cells').length]")
        await pg.click('[data-action="formeOpen"]'); await pg.wait_for_timeout(200)
        R['6 forme du jour']=await pg.evaluate("!!document.querySelector('#modal, .modal')")
        R['erreurs']=errs; await b.close()
asyncio.run(main())
for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
