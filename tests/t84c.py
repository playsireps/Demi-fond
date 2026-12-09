import asyncio, json
from playwright.async_api import async_playwright
URL="http://localhost:8765/index.html"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=await b.new_context(viewport={"width":1024,"height":768},accept_downloads=True); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:150]))
    await pg.add_init_script("window.__utt=[]; if(window.speechSynthesis){const o=speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak=u=>{__utt.push(u.text)}}")
    await pg.goto(URL); await pg.wait_for_timeout(1500); R={}
    await pg.evaluate("closeModal(); S.pin='1234'; S.role='prof'; ui.unlocked=true; cls().students.forEach((s,i)=>{s.vma=11+i%5}); persist()")
    # A. passerelles : suggestions de l'enseignant dans le QR de séance
    await pg.evaluate("go('echange','qr')"); await pg.wait_for_timeout(500)
    await pg.click('.sug-pan summary'); await pg.check('[data-sug="p"][data-id="allure"]'); await pg.wait_for_timeout(300); await pg.check('[data-sug="b"][data-id="vma"]'); await pg.wait_for_timeout(600)
    R['A1 suggestions dans le paquet']=await pg.evaluate("JSON.stringify(seancePacket('').sg)")
    R['A2 QR affiché avec suggestions']=await pg.evaluate("document.querySelectorAll('#qr-seance img,#qr-seance canvas').length")
    pk=await pg.evaluate("JSON.stringify(seancePacket(''))")
    await pg.evaluate(f"S.role='eleve'; applySeance({pk}); S.tabletSel=cls().students.slice(0,2).map(s=>s.id); localStorage.removeItem('demifond-eps-perso'); PERSO=null; go('eps')"); await pg.wait_for_timeout(300)
    R['A3 élève : suggestions affichées (EPS)']=await pg.evaluate("Array.from(document.querySelectorAll('.ps-mi b')).map(x=>x.textContent)")
    await pg.evaluate("ui.pjMe=runners()[0].id; go('epsApres')"); await pg.wait_for_timeout(200); R['A4 chapitre Après']=await pg.locator('.ps-strip').count()
    await pg.evaluate("go('perso')"); await pg.wait_for_timeout(200); R['A5 Mon entraînement']=await pg.locator('.ps-strip').count()
    await pg.evaluate("go('pPass')"); await pg.wait_for_timeout(200); R['A6 page passerelles']=[await pg.locator('.ps').count(), await pg.locator('.ps.sug').count(), await pg.evaluate("document.querySelector('.ps .ps-me b').textContent")]
    dest=[]
    for i in range(8):
        await pg.evaluate("go('pPass')"); await pg.wait_for_timeout(120)
        await pg.locator('.ps .btn.primary').nth(i).click(); await pg.wait_for_timeout(150); dest.append(await pg.evaluate("ui.view"))
    R['A7 « J’essaie » ouvre']=dest
    await pg.evaluate("go('pPass')"); await pg.click('.ps [data-action="bdOpen"] >> nth=0'); await pg.wait_for_timeout(120); R['A8 lien mini-BD']=await pg.evaluate("ui.view+'/'+ui.bdId")
    await pg.evaluate("perso().carnet.push({id:'zz',d:todayKey(),tpl:'libre',min:30,txt:'SECRET-PERSO',src:'manuel'}); persoSave()")
    R['A9 carnet perso absent du QR élève']=await pg.evaluate("JSON.stringify(resultsPacket()).indexOf('SECRET-PERSO')<0")
    pk2=json.loads(pk); pk2.pop('sg',None)
    await pg.evaluate(f"applySeance({json.dumps(pk2)}); go('eps')"); await pg.wait_for_timeout(200); R['A10 séance sans suggestion (ancien enseignant)']=[await pg.locator('.ps-strip').count(), await pg.locator('.ps-link').count()]
    # B. QR : aller-retour des paquets séance et résultats, mode photo
    R['B QR aller-retour']=await pg.evaluate("""(async()=>{const o={}; for(const [k,mk] of [['S',()=>seancePacket('')],['R',()=>resultsPacket().pkt||resultsPacket()]]){const obj=mk(); const pay=await encodePacket(obj); const back=await decodePacket(pay); o[k]={identique: JSON.stringify(back)===JSON.stringify(obj), parts: chunkQR(pay,k,qrChunk(k==='S'?QR_CHUNK_S:QR_CHUNK_R)).length}; } S.qrPhoto=true; o.photoS=chunkQR(await encodePacket(seancePacket('')),'S',qrChunk(QR_CHUNK_S)).length; S.qrPhoto=false; return o;})()""")
    # C. observation et évaluation côté élève
    await pg.evaluate("go('observer')"); await pg.wait_for_timeout(300)
    obs=await pg.evaluate("""(()=>{const ids=runners().map(s=>s.id); ui.obsRun=ids[0]; ui.obsBy=ids[1]; render(); const b=document.querySelector('[data-action="obsSet"]'); if(!b) return 'pas de bouton'; b.click(); const D=obsData(null, obsDay()); return JSON.stringify(D).length>2 ? 'enregistrée' : 'vide';})()""")
    R['C1 observation']=obs
    ev=await pg.evaluate("""(()=>{ if(EVC().mode==='none'){ return 'évaluation désactivée par défaut'; } return 'mode '+EVC().mode;})()""")
    R['C2 évaluation (réglage)']=ev
    await pg.evaluate("S.role='prof'; EVC().mode='both'; persist(); const pk=seancePacket(''); S.role='eleve'; applySeance(pk); go('eps')")
    await pg.evaluate("ui.pjMe=runners()[0].id; go('epsApres')"); await pg.wait_for_timeout(200)
    btn=await pg.locator('[data-action="evOpen"]').count(); R['C3 bouton évaluer']=btn
    if btn:
        await pg.click('[data-action="evOpen"]'); await pg.wait_for_timeout(300)
        R['C4 fenêtre évaluation']=await pg.evaluate("[!!document.querySelector('.modal, #modal'), document.querySelectorAll('[data-action=\"evSetA\"],[data-action=\"evSetC\"],[data-action=\"evDeg\"]').length]")
        clicked=await pg.evaluate("""(()=>{const b=document.querySelector('[data-action="evSetA"],[data-action="evDeg"]'); if(!b) return 0; b.click(); return 1;})()"""); await pg.wait_for_timeout(200)
        R['C5 saisie évaluation enregistrée']=await pg.evaluate("JSON.stringify(cls().autoEl||{}).length>2 || JSON.stringify(cls().coEl||{}).length>2 || JSON.stringify(cls().evalEl||{}).length>2")
        await pg.evaluate("closeModal()")
    # D. sauvegarde enseignant : export puis restauration
    await pg.evaluate("S.role='prof'; ui.unlocked=true; go('params','donnees')"); await pg.wait_for_timeout(300)
    async with pg.expect_download() as dl: await pg.evaluate("document.querySelector('[data-action=\"exportJson\"]').click()")
    d=await dl.value; path=await d.path(); data=json.load(open(path)); R['D1 export']=[d.suggested_filename, data.get('v'), len(data.get('classes',[]))]
    await pg.evaluate("S.classes[0].name='MODIFIÉ'; persist()")
    await pg.set_input_files('#jsonFile', path); await pg.wait_for_timeout(300); await pg.click('[data-action="modalOk"]'); await pg.wait_for_timeout(400)
    R['D2 restauration']=await pg.evaluate("S.classes[0].name")
    R['D3 données perso intactes après restauration']=await pg.evaluate("perso().carnet.some(x=>x.id==='zz')")
    # E. audio (lecture à voix haute)
    await pg.evaluate("S.role='eleve'; ui.bdId='coeur'; go('tBd')"); await pg.click('[data-action="bdRead"]'); await pg.wait_for_timeout(200)
    await pg.evaluate("ui.pExId='lente'; go('pEx')"); await pg.click('[data-action="pRead"]'); await pg.wait_for_timeout(200)
    R['E audio (énoncés envoyés à la synthèse vocale)']=await pg.evaluate("[__utt.length, (__utt[0]||'').slice(0,50), typeof speechSynthesis]")
    # F. tests VMA et jeux (calculs et écrans)
    await pg.evaluate("S.role='prof'; ui.unlocked=true")
    R['F1 VAMEVAL vamAt(0..3 min, départ 8)']=await pg.evaluate("[0,60,120,180].map(t=>vamAt(t,8))")
    vm=[]
    for t in ['cooper','vameval','leger','gacon']:
        await pg.evaluate(f"go('vma','{t}')"); await pg.wait_for_timeout(200); vm.append(await pg.evaluate("[ui.sub, document.querySelector('#main').innerText.length>200]"))
    R['F2 écrans tests VMA']=vm
    games=[]
    for t in ['frac','loups','aventuriers','kart']:
        n0=len(errs); await pg.evaluate(f"go('exos','{t}')"); await pg.wait_for_timeout(300)
        st=await pg.evaluate("""(()=>{const b=Array.from(document.querySelectorAll('#main [data-action]')).find(x=>/start|go|lancer|play|jouer/i.test(x.dataset.action+' '+x.textContent)&&!x.disabled); if(b){b.click(); return b.textContent.trim().slice(0,30)} return ''})()""")
        await pg.wait_for_timeout(500); games.append([t, st, len(errs)==n0])
    R['F3 jeux (bouton lancé, sans erreur)']=games
    for k,v in R.items(): print(k,'→',v)
    print('errs',errs); await b.close()
asyncio.run(main())
