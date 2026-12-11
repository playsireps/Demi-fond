import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        heads="[...document.querySelectorAll('.stu-t thead th')].map(t=>(t.childNodes[0]?t.childNodes[0].textContent:'').trim()).filter(Boolean)"
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentCourseId=S.settings.courses[0].id; go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['console en haut']=await pg.evaluate("(()=>{const c=document.querySelector('.stu-console'); const all=[...document.querySelectorAll('#main > section')]; return [!!c, all.indexOf(c)]})()")
        R['tuiles console']=await pg.evaluate("[...document.querySelectorAll('.stu-console .sto')].map(t=>t.querySelector('b').innerText+' | '+(t.querySelector('.sto-sw')||t.querySelector('.sto-must')).innerText+' | '+t.querySelector('.sto-r').innerText)")
        R['colonnes au départ']=await pg.evaluate(heads)
        for k in ['grp','proj','info']:
            await pg.click(f".stu-console [data-action=stoOpt][data-k={k}]"); await pg.wait_for_timeout(250)
        R['grp, projet, infos désactivés']=await pg.evaluate(heads)
        R['groupes sous le tableau masqués']=await pg.evaluate("!document.querySelector('#grp')")
        await pg.click(".stu-console [data-action=stoOpt][data-k=ev]"); await pg.wait_for_timeout(250)
        R['évaluation activée']=await pg.evaluate("["+heads+".includes('📝 Évaluation'), EVC().mode]")
        await pg.select_option(f"[data-evs='{await pg.evaluate('cls().students[1].id')}']","co"); await pg.wait_for_timeout(200)
        await pg.click(".stu-console [data-action=stoOpt][data-k=ev]"); await pg.wait_for_timeout(250)
        R['évaluation désactivée']=await pg.evaluate("["+heads+".includes('📝 Évaluation'), EVC().mode, EVC().prevMode, JSON.stringify(EVC().prevS)]")
        await pg.click(".stu-console [data-action=stoOpt][data-k=ev]"); await pg.wait_for_timeout(250)
        R['réactivée : réglage retrouvé']=await pg.evaluate("[EVC().mode, JSON.stringify(EVC().s)]")
        for k in ['grp','proj','info']:
            await pg.click(f".stu-console [data-action=stoOpt][data-k={k}]"); await pg.wait_for_timeout(250)
        R['tout réactivé']=await pg.evaluate(heads)
        await pg.screenshot(path="/tmp/t130_console.png")
        # cockpit · onglet Élèves
        await pg.click(".stu-console [data-action=stoCk]"); await pg.wait_for_timeout(400)
        R['cockpit onglet']=await pg.evaluate("[ui.view, ui.ckTab, [...document.querySelectorAll('.cockpit .tab')].map(t=>t.innerText)]")
        R['détails présents']=await pg.evaluate("[...document.querySelectorAll('.sto-grid.full .sto')].map(t=>t.querySelector('b').innerText+':'+!!t.querySelector('.sto-d'))")
        await pg.click(".sto-d [data-scol=sexe]"); await pg.wait_for_timeout(250)
        await pg.fill(".sto-d [data-attc]","88"); await pg.dispatch_event(".sto-d [data-attc]","change"); await pg.wait_for_timeout(250)
        await pg.select_option(".sto-d [data-ckcourse]", await pg.evaluate("S.settings.courses[1].id")); await pg.wait_for_timeout(250)
        R['course changée dans le cockpit']=await pg.evaluate("course().name")
        await pg.select_option(".sto-d [data-ckcourse]", await pg.evaluate("S.settings.courses[0].id")); await pg.wait_for_timeout(250)
        R['rappel attendus']=await pg.evaluate("[...document.querySelectorAll('.sto')].find(t=>t.innerText.includes('Attendus')).querySelector('.sto-r').innerText")
        await pg.click("[data-action=ckCmode][data-v=impose]"); await pg.wait_for_timeout(250)
        R['contrat imposé']=await pg.evaluate("[imposed(), [...document.querySelectorAll('.sto')].find(t=>t.innerText.includes('Projet')).querySelector('.sto-r').innerText]")
        await pg.click("[data-action=ckCmode][data-v=choisi]"); await pg.wait_for_timeout(250)
        await pg.screenshot(path="/tmp/t130_ck.png", full_page=True)
        await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(300)
        R['tableau après cockpit']=await pg.evaluate("["+heads+".includes('F / G'), document.querySelector('[data-attc]').value]")
        # cockpit · onglet Carnet
        await pg.evaluate("ui.ckTab='carnet'; go('home')"); await pg.wait_for_timeout(400)
        R['carnet : options']=await pg.evaluate("[...document.querySelectorAll('.sto')].map(t=>t.querySelector('b').innerText+' | '+t.querySelector('.sto-sw').innerText)")
        R['carnet : aperçu']=await pg.evaluate("!!document.querySelector('.cockpit .cn-pv')")
        await pg.click("[data-action=cnOpt][data-k=fc]"); await pg.wait_for_timeout(300)
        R['FC désactivée → aperçu sans FC']=await pg.evaluate("[CN().fc, !document.querySelector('.cn-pv-in [data-pv-cn=fcr]')]")
        await pg.click("[data-action=cnOpt][data-k=ress]"); await pg.wait_for_timeout(300)
        r1=await pg.evaluate("JSON.stringify(CN().ress)")
        await pg.click("[data-action=cnOpt][data-k=ress]"); await pg.wait_for_timeout(300)
        R['ressentis off puis on']=[r1, await pg.evaluate("JSON.stringify(CN().ress)")]
        await pg.click("[data-action=cnOpt][data-k=fc]"); await pg.wait_for_timeout(300)
        sid2=await pg.evaluate("runners()[2].id")
        await pg.select_option("#cnPvPick", sid2); await pg.wait_for_timeout(300)
        R['aperçu autre élève']=await pg.evaluate(f"[ui.cnPv==='{sid2}', ui.ckTab]")
        await pg.click("[data-action=cnOpt][data-k=on]"); await pg.wait_for_timeout(300)
        R['carnet non proposé']=await pg.evaluate("[CN().on, document.querySelectorAll('.sto-grid .sto-sw:disabled').length, document.querySelector('.cn-pv-p').innerText.includes('pas proposé')]")
        await pg.click("[data-action=cnOpt][data-k=on]"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/t130_cn.png", full_page=True)
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
