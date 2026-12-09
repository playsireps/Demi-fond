import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8786"
R={}
async def setv(pg, sel, val):
    await pg.fill(sel, str(val)); await pg.dispatch_event(sel, "change"); await pg.wait_for_timeout(150)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366})
        pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        # Données fictives : course test de 6 min, plots 50 m, 4 élèves VMA 10 (1 plot = 5 % VMA)
        await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; S.settings.plotDist=50; S.settings.soucoupe=false; S.settings.scoring.contratMode='choisi'; S.settings.scoring.targetUnit='pct';
          const c={id:'ctT',name:'Course test PED',type:'time',periods:[{dur:360,pct:85}],rest:0}; S.settings.courses.push(c); S.currentCourseId='ctT';
          const L=cls().students; window.TS=L.slice(0,4).map(s=>s.id); L.slice(0,4).forEach(s=>{s.vma=10; s.runs=true;});
          L[0].equipe='Rouge'; L[1].equipe='Rouge'; L[2].equipe='Bleu'; L[3].equipe='Bleu'; persist(); go('projet','pilotage');""")
        await pg.wait_for_timeout(400)
        R['onglet pilotage']=await pg.evaluate("[ui.view,ui.sub,!!document.querySelector('.ct-pil'), [...document.querySelectorAll('.tabs .tab')].map(t=>t.innerText).slice(0,3)]")
        # 1. Hiérarchie des attendus (saisie réelle)
        await setv(pg,'input[data-att="c"][data-k="min"]',80); await setv(pg,'input[data-att="c"][data-k="max"]',90)
        await setv(pg,'input[data-att="g"][data-key="bleu"][data-k="min"]',75)
        await pg.click(f'[data-action="ctDet"][data-sid="{await pg.evaluate("TS[0]")}"]'); await pg.wait_for_timeout(200)
        sid0=await pg.evaluate("TS[0]")
        await setv(pg,f'input[data-att="s"][data-key="{sid0}"][data-k="min"]',70); await setv(pg,f'input[data-att="s"][data-key="{sid0}"][data-k="max"]',72)
        R['1 hiérarchie (élève, groupe Rouge→classe, groupe Bleu)']=await pg.evaluate("TS.map(id=>{const s=cls().students.find(x=>x.id===id), a=ctAtt(s,0); return [s.equipe,a.src,a.min,a.max]})")
        await pg.click('[data-action="attClr"][data-lvl="c"]'); await pg.wait_for_timeout(150)
        R['1b classe effacée → % série pour Rouge']=await pg.evaluate("(()=>{const s=cls().students.find(x=>x.id===TS[1]), a=ctAtt(s,0); return [a.src,a.min,a.max]})()")
        await pg.evaluate("ctRace().att={}; persist(); renderPilotage()")
        # 2. Projets via l'écran Contrats (saisie réelle), trace initiale, validation
        await pg.evaluate("go('projet','contrats')"); await pg.wait_for_timeout(300)
        await pg.evaluate(f"ui.ctOpen={{}}; ui.ctOpen['{sid0}']=true; renderVma()"); await pg.wait_for_timeout(200)
        await setv(pg,f'#tg-{sid0}-0',85)
        R['2a projet saisi, pas de trace initiale']=await pg.evaluate("[race().targets[TS[0]], ctRace().pinit[TS[0]]||null]")
        await pg.evaluate(f"ui.ctOpen['{sid0}']=true; renderVma()"); await setv(pg,f'#tg-{sid0}-0',90)
        R['2b projet modifié → initial conservé']=await pg.evaluate("[race().targets[TS[0]], (ctRace().pinit[TS[0]]||{}).v]")
        await pg.evaluate("go('projet','pilotage')"); await pg.wait_for_timeout(200)
        await pg.click(f'[data-action="ctVal"][data-sid="{sid0}"]'); await pg.wait_for_timeout(200)
        R['2c validé']=await pg.evaluate("[ctRace().cv[TS[0]].st, ctRace().cv[TS[0]].v, race().targets[TS[0]]]")
        # 3. Ajustement proposé (projet inchangé), puis appliqué (trace conservée)
        sid1=await pg.evaluate("TS[1]")
        await pg.evaluate(f"race().targets['{sid1}']=[100]; persist(); renderPilotage()")
        await pg.click(f'[data-action="ctAdj"][data-sid="{sid1}"]'); await pg.wait_for_timeout(250)
        await pg.fill('#modalRoot input', '88'); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(250)
        R['3a proposition 88 : projet inchangé']=await pg.evaluate("[ctRace().cv[TS[1]], race().targets[TS[1]]]")
        await pg.click(f'[data-action="ctApply"][data-sid="{sid1}"]'); await pg.wait_for_timeout(250); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(250)
        R['3b appliqué (confirmation)']=await pg.evaluate("[race().targets[TS[1]], ctRace().cv[TS[1]].st, ctRace().cv[TS[1]].from, (ctRace().pinit[TS[1]]||{}).v]")
        # 4. Les 4 cas du prompt : (attendu, projet, réalisé) → analyse et 3 écarts
        await pg.evaluate("""(()=>{const r=ctRace(); r.att={s:{}}; r.cv={}; r.pinit={}; const C=[[85,85,85],[90,75,75],[85,100,80],[85,85,95]];
           TS.forEach((id,i)=>{ r.att.s[id]={min:C[i][0],max:C[i][0]}; race().targets[id]=[C[i][1]]; race().counts[id]=[C[i][2]/5]; }); persist(); renderPilotage();})()""")
        R['4 cas du prompt']=await pg.evaluate("TS.map(id=>{const R=ctRow(cls().students.find(x=>x.id===id)); return {att:R.att[0].min, proj:R.pv[0], real:R.real[0], e1:R.e1, e2:R.e2, e3:R.e3, analyse:R.an}})")
        R['4b affichage tableau']=await pg.evaluate("[...document.querySelectorAll('.ct-pil > tbody > tr:not(.ct-det)')].filter(tr=>TS.some(id=>tr.innerHTML.includes(id))).map(tr=>tr.querySelector('.ct-e b').innerText)")
        # 5. Fourchette : 80–90, projet 84 → écart 0 ; tolérance réglable
        await pg.evaluate("ctRace().att.s[TS[0]]={min:80,max:90}; race().targets[TS[0]]=[84]; race().counts[TS[0]]=[18]; renderPilotage()")
        R['5 fourchette 80–90, projet 84, réalisé 90']=await pg.evaluate("(()=>{const R=ctRow(cls().students.find(x=>x.id===TS[0])); return [R.e1,R.e2,R.e3,R.an]})()")
        await setv(pg,'input[data-cttol]',8)
        R['5b tolérance 8 → analyse']=await pg.evaluate("[CTS().ctTol, ctRow(cls().students.find(x=>x.id===TS[0])).an]")
        await setv(pg,'input[data-cttol]',2.5)
        # 6. Filtres
        R['6 filtres (compteurs)']=await pg.evaluate("[...document.querySelectorAll('[data-action=ctF]')].map(b=>b.innerText)")
        await pg.click('[data-action="ctF"][data-v="manquant"]'); await pg.wait_for_timeout(150)
        R['6b filtre manquants : lignes']=await pg.evaluate("document.querySelectorAll('.ct-pil > tbody > tr:not(.ct-det)').length")
        await pg.click('[data-action="ctF"][data-v="all"]')
        # 7. VMA absente
        await pg.evaluate("cls().students.find(x=>x.id===TS[3]).vma=null; renderPilotage()")
        R['7 VMA absente']=await pg.evaluate("ctRow(cls().students.find(x=>x.id===TS[3])).an")
        await pg.evaluate("cls().students.find(x=>x.id===TS[3]).vma=10; persist()")
        # 8. Contrat imposé
        await pg.evaluate("S.settings.scoring.contratMode='impose'; renderPilotage()")
        R['8 imposé']=await pg.evaluate("TS.map(id=>{const R=ctRow(cls().students.find(x=>x.id===id)); return [R.pS,R.an,R.e2]})")
        await pg.evaluate("S.settings.scoring.contratMode='choisi'; persist()")
        # 9. Cockpit
        await pg.evaluate("ui.ckTab='avant'; go('home')"); await pg.wait_for_timeout(250)
        R['9 cockpit avant']=await pg.evaluate("[...document.querySelectorAll('.ck-row b')].map(b=>b.innerText).filter(t=>/attendu|projet/i.test(t))")
        # 10. Archivage : instantané, puis indépendance vis-à-vis d'une modification ultérieure
        await pg.evaluate("S.history=S.history.filter(h=>h.courseId!=='ctT'); archive()"); await pg.wait_for_timeout(200)
        snap=await pg.evaluate("(()=>{const h=S.history.find(h=>h.courseId==='ctT'); return h.results.filter(r=>TS.includes(r.sid)).map(r=>r.ct)})()")
        await pg.evaluate("ctRace().att.s[TS[1]]={min:60,max:60}; race().targets[TS[1]]=[50]; persist()")
        snap2=await pg.evaluate("(()=>{const h=S.history.find(h=>h.courseId==='ctT'); return h.results.filter(r=>TS.includes(r.sid)).map(r=>r.ct)})()")
        R['10 archive ct (élève 2)']=snap[1]; R['10b historique inchangé après modification']=snap==snap2
        # 11. Indépendance entre courses + copie
        R['11 autre course sans attendu']=await pg.evaluate("(()=>{const o=S.currentCourseId; S.currentCourseId=S.settings.courses[0].id; const a=ctAtt(cls().students.find(x=>x.id===TS[1]),0); S.currentCourseId=o; return [a.src,a.min]})()")
        await pg.evaluate("go('projet','pilotage')"); await pg.click('[data-action="attCopy"]'); await pg.wait_for_timeout(200); await pg.click('#modalRoot [data-action="modalOk"]'); await pg.wait_for_timeout(200)
        R['11b après copie']=await pg.evaluate("(()=>{const o=S.currentCourseId; S.currentCourseId=S.settings.courses[0].id; const a=ctAtt(cls().students.find(x=>x.id===TS[1]),0); S.currentCourseId=o; return [a.src,a.min]})()")
        # 12. QR de séance : ct transmis et appliqué sur une tablette élève ; ancien paquet sans ct
        await pg.evaluate("ctRace().cv[TS[2]]={st:'ajuster',adj:82,at:Date.now()}; persist()")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        R['12 paquet ct présent']=await pg.evaluate(f"(()=>{{const p={pkt}; return !!(p.ct&&p.ct.ctT&&p.ct.ctT.a&&p.ct.ctT.v)}})()")
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append("élève:"+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1200)
        # nouvelle tablette élève (stockage séparé : on vide l'état puis on applique le paquet)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt});"); await pg2.wait_for_timeout(300)
        R['12b élève : attendus reçus']=await pg2.evaluate("(()=>{S.currentCourseId='ctT'; const s=cls().students.find(x=>x.id===TS0); return s? [ctAtt(s,0).src, ctAtt(s,0).min, ctAtt(s,0).max] : 'élève absent'})()".replace("TS0",json.dumps(await pg.evaluate("TS[1]"))))
        sid2=await pg.evaluate("TS[2]")
        await pg2.evaluate(f"S.tabletSel=null; ui.pjMe={json.dumps(sid2)}; S.currentCourseId='ctT'; ui.view='projetEl'; renderPjEleve()"); await pg2.wait_for_timeout(300)
        R['12c élève : bloc affiché']=await pg2.evaluate("(document.querySelector('.ct-me')||{}).innerText||'absent'")
        R['12d élève : pas de données des autres élèves dans le bloc']=await pg2.evaluate("document.querySelectorAll('.ct-me').length")
        old=await pg.evaluate("(()=>{const p=seancePacket(); delete p.ct; return JSON.stringify(p)})()")
        await pg2.evaluate(f"applySeance({old})")
        R['12e ancien paquet sans ct → attendus vidés']=await pg2.evaluate("JSON.stringify(raceFor(cls(),'ctT').att)")
        # 13. Saisie groupée : trace initiale
        await pg.evaluate("ctRace().pinit={}; race().targets[TS[0]]=[80]; persist(); go('projet','contrats')"); await pg.wait_for_timeout(200)
        await pg.fill('#bulkPct','87'); await pg.click('[data-action="bulkPct"]'); await pg.wait_for_timeout(200)
        R['13 « appliquer à tous » : initial conservé']=await pg.evaluate("[(ctRace().pinit[TS[0]]||{}).v, race().targets[TS[0]]]")
        R['erreurs JS']=errs
        await b.close()
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
asyncio.run(main())
