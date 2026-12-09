import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e))); R={}
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.settings.evEl={mode:'both',when:'seance'}; const pl=cyclePlan()[0]; pl.date=todayKey(); pl.pil=[CY().piliers[0].id]; persist(); go('prep','obs')"); await pg.wait_for_timeout(200)
        R['1 options']=await pg.evaluate("[...document.querySelectorAll('.ev-opts .opt-l')].map(e=>e.innerText)")
        await pg.click('[data-action=evCfg][data-k=pil][data-v=choix]'); await pg.wait_for_timeout(100)
        ids=await pg.evaluate("pilOn().slice(1,3).map(p=>p.id)")
        for i in ids: await pg.click(f'[data-action=evPil][data-v="{i}"]'); await pg.wait_for_timeout(80)
        await pg.click('[data-action=evOpt][data-k=crit]'); await pg.wait_for_timeout(80)
        await pg.click('[data-action=evOpt][data-k=com]'); await pg.wait_for_timeout(80)
        await pg.click('[data-action=evCfg][data-k=coWho][data-v=plan]'); await pg.wait_for_timeout(80)
        await pg.click('[data-action=evXAdd]'); await pg.wait_for_timeout(100)
        await pg.fill('[data-evx="0"][data-k=t]','Je respecte les consignes'); await pg.dispatch_event('[data-evx="0"][data-k=t]','change')
        await pg.fill('[data-evx="0"][data-k=d3]','Toujours, sans rappel'); await pg.dispatch_event('[data-evx="0"][data-k=d3]','change')
        await pg.evaluate("const P_=obsPlan(); const L=runners(); P_.groups=[{ids:[L[0].id,L[1].id]}]; P_.recip=true; persist()")
        R['1b réglage']=await pg.evaluate("(c=>({pil:c.pil,sel:c.pilSel.length,crit:c.crit,com:c.com,co:c.coWho,x:c.extra}))(EVX())")
        pk=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await b.new_page(viewport={"width":1024,"height":1366}); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate("localStorage.clear(); location.reload()"); await pg2.wait_for_timeout(1500)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pk}); persist(); ui.evMe=runners()[0].id; ui.evMode='auto'; go('evalgrid')"); await pg2.wait_for_timeout(250)
        R['2 élève : éléments évalués']=await pg2.evaluate("[...document.querySelectorAll('.ob-pil h3')].map(h=>h.innerText)")
        R['2b critères masqués / descripteur ajouté']=await pg2.evaluate("[document.querySelectorAll('.pil-crit').length, [...document.querySelectorAll('.ob-pil')].pop().innerText.includes('Toujours, sans rappel')]")
        await pg2.evaluate("document.querySelector('[data-action=evSetA]').click()"); await pg2.wait_for_timeout(100)
        await pg2.fill('[data-evrem=auto]','Partir moins vite'); await pg2.dispatch_event('[data-evrem=auto]','change'); await pg2.wait_for_timeout(100)
        await pg2.evaluate("ui.evMode='co'; render()"); await pg2.wait_for_timeout(150)
        R['2c co-éval : binôme seul']=await pg2.evaluate("[document.querySelectorAll('[data-action=evRun]').length, runners().length-1]")
        rp=await pg2.evaluate("JSON.stringify(resultsPacket().pkt)") if await pg2.evaluate("typeof resultsPacket==='function'") else None
        R['2d remarque transmise']=await pg2.evaluate(f"(p=>Object.values(p.ae.o)[0].com)({rp})") if rp else 'resultsPacket ?'
        if rp:
            await pg.evaluate(f"applyResults({rp}); go('piliers','auto')"); await pg.wait_for_timeout(200)
            R['2e enseignant : colonne critère + remarque']=await pg.evaluate("[[...document.querySelectorAll('#main thead th')].map(t=>t.innerText.split('\\n')[0]).slice(-3), (document.querySelector('#main tbody tr')||{innerText:''}).innerText.includes('Partir moins vite')]")
        # 3 contrats
        await pg.evaluate("S.settings.scoring.contratMode='choisi'; go('projet','contrats')"); await pg.wait_for_timeout(250)
        R['3a ordre des parties']=await pg.evaluate("[...document.querySelectorAll('#main section.panel h2')].map(h=>h.innerText.slice(0,40))")
        R['3b pilotage replié']=await pg.evaluate("[!document.querySelector('table.ct-pil'), !!document.querySelector('[data-action=ctPilOn]')]")
        R['3c détail replié']=await pg.evaluate("[!document.querySelector('[data-tref]'), document.querySelectorAll('.pj-v').length]")
        sid=await pg.evaluate("runners()[0].id")
        await pg.click(f'[data-action=ctValP][data-sid="{sid}"]'); await pg.wait_for_timeout(150)
        R['3d validé un']=await pg.evaluate(f"ctRace().cv['{sid}']")
        await pg.click('[data-action=ctValAll][data-scope=proj]'); await pg.wait_for_timeout(150); await pg.click('[data-action=modalOk]'); await pg.wait_for_timeout(200)
        R['3e tous validés']=await pg.evaluate("[runners().filter(s=>ctRace().cv[s.id]&&ctRace().cv[s.id].st==='valide').length, runners().length]")
        await pg.evaluate("ctRace().cv={}; persist(); render()"); await pg.wait_for_timeout(150)
        await pg.click('[data-action=ctValAll][data-scope=att]'); await pg.wait_for_timeout(150); await pg.click('[data-action=modalOk]'); await pg.wait_for_timeout(200)
        R['3f attendus : tous validés']=await pg.evaluate("runners().filter(s=>ctRace().cv[s.id]&&ctRace().cv[s.id].st==='valide').length")
        await pg.click('[data-action=pjDet]'); await pg.wait_for_timeout(200)
        R['3g détail ouvert']=await pg.evaluate("[!!document.querySelector('[data-tref]'), [...document.querySelectorAll('#main h2')].map(h=>h.innerText.slice(0,30)).filter(t=>/Détail/.test(t))]")
        await pg.evaluate("document.querySelector('[data-action=ctPilOn]').click()"); await pg.wait_for_timeout(200)
        R['3h pilotage ouvert']=await pg.evaluate("!!document.querySelector('table.ct-pil')")
        await pg.evaluate("ui.ctPilOn=false; go('projet','pilotage')"); await pg.wait_for_timeout(200)
        R['3i ancien lien pilotage']=await pg.evaluate("!!document.querySelector('table.ct-pil')")
        await pg.evaluate("S.settings.scoring.contratMode='impose'; ui.pjDet=false; render()"); await pg.wait_for_timeout(150)
        R['3j imposé']=await pg.evaluate("[!document.querySelector('[data-action=ctValAll]'), (document.querySelector('.pj-val')||{}).innerText.slice(0,60)]")
        await pg.evaluate("S.settings.scoring.contratMode='choisi'; persist()")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
