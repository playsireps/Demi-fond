import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1280,900,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
            await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); if(!W_().list.length){W_().list.push(Object.assign({},WU_SUGG[0],{id:'w1'}));} const p=cyclePlan()[0]; p.date=todayKey(); p.items=['warm:'+W_().list[0].id,'course:'+S.settings.courses[0].id,'course:'+S.settings.courses[1].id]; persist(); go('home')""")
            await pg.wait_for_timeout(300)
            await pg.click("#profNav [data-key=lecons], #profNav .pn:nth-child(3)"); await pg.wait_for_timeout(300)
            R[tag+' leçon : lignes']=await pg.evaluate("[...document.querySelectorAll('.lec-rec .lec-step')].map(x=>x.querySelector('b').innerText+' — '+x.querySelector('.hint').innerText)")
            R[tag+' leçon : retour']=await pg.evaluate("[...document.querySelectorAll('#main [data-action=goBack], #main [data-view=home].btn.small')].map(x=>x.innerText)")
            await pg.click(".lec-step:has-text(\"Attentes de l'enseignant\") button"); await pg.wait_for_timeout(400)
            R[tag+' page attentes']=await pg.evaluate("[document.querySelector('#tb-main').innerText,[...document.querySelectorAll('#main > section, #main > div.row')].map(x=>((x.querySelector('h2')||x).innerText||'').split('\\n')[0].slice(0,50)), [...document.querySelectorAll('#main [data-action=goBack]')].map(x=>x.innerText), document.querySelectorAll('#main [data-action=goBack], #main .btn-row [data-view=home]').length]")
            if tag=="tab": await pg.screenshot(path="/tmp/t152_attentes.png")
            await pg.click("#main [data-action=goBack]"); await pg.wait_for_timeout(300)
            R[tag+' retour → leçon']=await pg.evaluate("[ui.view,ui.sub]")
            await pg.click(".lec-step:has-text(\"Projet de l'élève\") button"); await pg.wait_for_timeout(400)
            R[tag+' page projet']=await pg.evaluate("[document.querySelector('#tb-main').innerText,[...document.querySelectorAll('#main > section')].map(x=>((x.querySelector('h2')||x).innerText||'').split('\\n')[0].slice(0,50)), !!document.querySelector('#ctAtt'), !!document.querySelector('[data-action=formeOpen]')]")
            if tag=="tab": await pg.screenshot(path="/tmp/t152_projet.png")
            # chaîne : projet → élèves (nav) → retour = projet
            await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(300)
            R[tag+' bouton retour sur Élèves']=await pg.evaluate("document.querySelector('#main [data-action=goBack]').innerText")
            await pg.click("#main [data-action=goBack]"); await pg.wait_for_timeout(300)
            R[tag+' retour → projet']=await pg.evaluate("[ui.view,ui.sub]")
            await pg.click("#main [data-action=goBack]"); await pg.wait_for_timeout(300)
            R[tag+' retour → leçon']=await pg.evaluate("[ui.view,ui.sub]")
            # chrono depuis la leçon
            await pg.evaluate("go('course','')"); await pg.wait_for_timeout(300)
            R[tag+' chrono : retour']=await pg.evaluate("document.querySelector('#main [data-action=goBack]').innerText")
            # contrat imposé
            await pg.evaluate("go('projet','projEl')"); await pg.wait_for_timeout(200)
            await pg.evaluate("S.settings.scoring.contratMode='impose'; persist(); render()")
            R[tag+' projet si imposé']=await pg.evaluate("[imposed(), [...document.querySelectorAll('#main > section h2')].map(x=>x.innerText.slice(0,40))]")
            await pg.evaluate("go('home')"); await pg.wait_for_timeout(200)
            R[tag+' accueil vide l historique']=await pg.evaluate("(ui.hist||[]).length")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
