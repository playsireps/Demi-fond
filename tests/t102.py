import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8794"
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        # Accueil élève : chaque tuile mène au même écran qu'avant
        await pg.evaluate("closeModal(); S.role='eleve'; persist(); go('home')"); await pg.wait_for_timeout(200)
        R['1 accueil : slogans absents']=await pg.evaluate("!/toi de jouer|je bouge pour la vie/i.test(document.querySelector('#main').innerText)")
        R['1b intitulés']=await pg.evaluate("[...document.querySelectorAll('.gx-tag,.gx-h')].map(e=>e.textContent)")
        res=[]
        for sel in ['.gx-eps','.gx-perso','.gx-tools']:
            await pg.evaluate("go('home')"); await pg.wait_for_timeout(150)
            await pg.click(sel); await pg.wait_for_timeout(250)
            res.append([sel, await pg.evaluate("ui.view")])
            await pg.evaluate("closeModal&&closeModal()")
        R['2 tuiles → vues']=res
        await pg.evaluate("go('home')"); await pg.click('.gx-foot [data-action="about"]'); await pg.wait_for_timeout(200)
        R['3 À propos : auteurs']=await pg.evaluate("document.querySelector('#modal, .modal').innerText.match(/Auteurs[\\s\\S]{0,120}/)[0].replace(/\\n/g,' | ')")
        await pg.evaluate("closeModal()")
        R['3b signature']=await pg.evaluate("[document.querySelector('#signature').innerText, document.querySelector('#signature').title]")
        # Enseignant : contrats dans Je prépare
        await pg.evaluate("S.role='prof'; ui.unlocked=true; persist(); go('uni','prepare')"); await pg.wait_for_timeout(200)
        R['4 univers Je prépare']=await pg.evaluate("[...document.querySelectorAll('.uni-ref .pm-btn')].map(b=>b.firstChild.textContent.trim())")
        await pg.click('.uni-ref .pm-btn[data-view="projet"]'); await pg.wait_for_timeout(250)
        R['5 écran Contrats']=await pg.evaluate("({vue:ui.view+'/'+ui.sub, onglets:[...document.querySelectorAll('.tabs [role=tab], .tabs button')].map(b=>b.innerText.trim()+(b.getAttribute('aria-selected')==='true'||b.classList.contains('on')?'*':'')), retour:(document.querySelector('#main .btn-row .btn, #main .btn.small')||{}).innerText, nav:(document.querySelector('#profNav [aria-current]')||{}).innerText, att:!!document.querySelector('#ctAtt'), obj:!!document.querySelector('#ctObj')})")
        await pg.evaluate("go('projet','pilotage')"); await pg.wait_for_timeout(200)
        R['6 ancien lien pilotage']=await pg.evaluate("[ui.view+'/'+ui.sub, !!document.querySelector('#ctAtt')]")
        await pg.evaluate("go('uni','contrats')"); await pg.wait_for_timeout(200)
        R['7 ancien univers contrats → Je prépare']=await pg.evaluate("document.querySelector('#main h2').innerText")
        await pg.evaluate("go('uni','eleves')"); await pg.wait_for_timeout(150)
        await pg.evaluate("go('home')"); await pg.wait_for_timeout(300)
        btn=await pg.query_selector('[data-view="projet"][data-sub="contrats"]')
        R['8 cockpit : bouton Contrats']=bool(btn)
        if btn: await btn.click(); await pg.wait_for_timeout(200); R['8b']=await pg.evaluate("ui.view+'/'+ui.sub")
        R['9 cartes univers (cockpit)']=await pg.evaluate("[...document.querySelectorAll('.uni-card h3')].map(h=>h.innerText)")
        R['erreurs']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
