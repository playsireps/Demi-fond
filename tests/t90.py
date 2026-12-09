import asyncio, json
from playwright.async_api import async_playwright
R={}
INIT="""(()=>{const _D=Date; window.__off=0; class D2 extends _D{constructor(...a){ if(a.length) super(...a); else super(_D.now()+window.__off);} static now(){return _D.now()+window.__off;}} window.Date=D2;})();"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8790/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("""(()=>{closeModal(); S.role='prof'; ui.unlocked=true; const P=cyclePlan(); const plus=n=>{const d=new Date(); d.setDate(d.getDate()+n); return todayKey(d);}; P.forEach(q=>q.date=''); P[0].date=plus(-10); P[1].date=plus(2); P[1].title='Séance test J+2'; P[2].date=plus(9); persist(); go('prep','prog');})()""")
        await pg.wait_for_timeout(200)
        await pg.fill('input[data-cyw="a"]','3'); await pg.dispatch_event('input[data-cyw="a"]','change'); await pg.fill('input[data-cyw="b"]','2'); await pg.dispatch_event('input[data-cyw="b"]','change'); await pg.wait_for_timeout(100)
        R['1 fenêtre réglée']=await pg.evaluate("JSON.stringify(CYW())")
        R['1b séance du QR']=await pg.evaluate("[(qrLesson()||{}).title, (qrLesson()||{}).date===cyclePlan()[1].date]")
        # contenus par catégorie (carte S2)
        await pg.click('[data-action="pgAdd"][data-i="1"][data-c="jeu"]'); await pg.wait_for_timeout(150)
        R['2 sélecteur Jeux']=await pg.evaluate("[...document.querySelectorAll('.pg-pick .pg-chip')].map(b=>b.innerText).slice(0,6)")
        await pg.click('.pg-pick [data-v="loups"]'); await pg.wait_for_timeout(150)
        await pg.click('[data-action="pgAdd"][data-i="1"][data-c="test"]'); await pg.wait_for_timeout(150)
        await pg.click('.pg-pick [data-v="test:vameval"]'); await pg.wait_for_timeout(150)
        R['2b contenus de S2']=await pg.evaluate("cyclePlan()[1].items")
        R['2c lien Régler (tests)']=await pg.evaluate("(b=>b?[b.dataset.view,b.dataset.sub]:null)(document.querySelector('.pg-pick [data-view]'))")
        await pg.evaluate("document.querySelector('.pg-x[data-v=\"loups\"][data-i=\"1\"]').click()"); await pg.wait_for_timeout(150)
        R['2d retrait ✕']=await pg.evaluate("cyclePlan()[1].items")
        R['3 piliers affichés (retenus / tous)']=[await pg.evaluate("[document.querySelectorAll('.prog-card')[1].querySelectorAll('.pg-chip.pil').length, pilOn().length, CY().piliers.length]")]
        await pg.evaluate("document.querySelector('[data-action=\"pgAllPil\"]').click()"); await pg.wait_for_timeout(150)
        R['3 piliers affichés (retenus / tous)'].append(await pg.evaluate("document.querySelectorAll('.prog-card')[1].querySelectorAll('.pg-chip.pil').length"))
        R['4 bouton Ouvrir absent / Lancer la leçon']=await pg.evaluate("[document.querySelectorAll('[data-action=\"pgGo\"]').length, document.querySelectorAll('.prog-card [data-view=\"course\"]').length]")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        R['5 paquet']=await pg.evaluate(f"(p=>[p.ld===cyclePlan()[1].date, p.win, p.sd&&p.sd.t])({pkt})")
        # élève, horloge décalée
        pg2=await ctx.new_page(); await pg2.add_init_script(INIT); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto("http://localhost:8790/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); S.tabletSel=null; persist();")
        res=[]
        for off in [0,2,4,5]:
            await pg2.evaluate(f"window.__off={off}*864e5")
            res.append([off, await pg2.evaluate("[seanceAvant(), seanceToday(), seanceApres(), dayKey()===S.seance.ld]")])
        R['6 J−2, J, J+2, J+3 → [avant, pendant, après]']=res
        await pg2.evaluate("window.__off=0; go('eps')"); await pg2.wait_for_timeout(200)
        R['6b bandeau élève (J−2)']=await pg2.evaluate("(document.querySelector('.ep2-win')||{}).innerText||'absent'")
        await pg2.evaluate("go('course')"); await pg2.wait_for_timeout(100)
        R['6c J−2 : écran de course fermé']=await pg2.evaluate("ui.view")
        # projet saisi à J−2, envoyé à J+2 : rangé sous la date de la leçon
        await pg2.evaluate("const s=cls().students[0]; pjRec(s.id).st[pjKey(S.settings.courses[0])]=[85,85,85]; persist();")
        await pg2.evaluate("window.__off=2*864e5")
        rp=await pg2.evaluate("(()=>{const r=resultsPacket(); return [r.pkt.pj && r.pkt.pj.d, S.seance.ld]})()")
        R['7 QR des saisies à J+2 : date du projet = date de la leçon']=rp[0]==rp[1]
        # ancien QR sans ld
        old=await pg.evaluate("(()=>{const p=seancePacket(); delete p.ld; delete p.win; return JSON.stringify(p)})()")
        await pg2.evaluate(f"window.__off=0; applySeance({old})")
        R['8 ancien QR : jour du scan seulement']=await pg2.evaluate("[seanceToday(), seanceAvant(), seanceApres(), S.seance.ld]")
        # visionneuse PDF
        await pg.evaluate("download('fiche-test.pdf', new Blob(['%PDF-1.4\\n'],{type:'application/pdf'}))"); await pg.wait_for_timeout(300)
        R['9 visionneuse PDF ouverte']=await pg.evaluate("[!!document.querySelector('#pdfView'), !!document.querySelector('#pdfView iframe'), (document.querySelector('#pdfView [data-action=\"pdfClose\"]')||{}).innerText]")
        await pg.click('#pdfView [data-action="pdfClose"]'); await pg.wait_for_timeout(150)
        R['9b fermée']=await pg.evaluate("!document.querySelector('#pdfView')")
        R['erreurs JS']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
