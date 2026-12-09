import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8796"
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; persist(); go('carnetcfg','carnet')"); await pg.wait_for_timeout(200)
        # --- grilles de ressentis
        R['1 ordre des panneaux']=await pg.evaluate("[...document.querySelectorAll('#main section.panel > h2')].map(h=>h.innerText).slice(0,3)")
        await pg.fill('input[data-rgt="borg"]','Effort ressenti (0 à 10)'); await pg.dispatch_event('input[data-rgt="borg"]','change')
        await pg.fill('input[data-rgo="parole|0"]','Je parle sans problème'); await pg.dispatch_event('input[data-rgo="parole|0"]','change')
        await pg.click('[data-action="rgOAdd"][data-g="parole"]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action="rgNew"]'); await pg.wait_for_timeout(150)
        gid=await pg.evaluate("Object.keys(CN().rg).find(k=>/^g/.test(k))")
        await pg.check(f'input[data-cnress="{gid}"]'); await pg.dispatch_event(f'input[data-cnress="{gid}"]','change')
        await pg.fill(f'input[data-rgt="{gid}"]','Motivation'); await pg.dispatch_event(f'input[data-rgt="{gid}"]','change')
        R['2 grilles modifiées']=await pg.evaluate("[RG().borg.t, RG().parole.o, RG()['%s'].t, CN().ress]"%gid)
        # --- réussite d'une série
        await pg.evaluate("go('prep','points')"); await pg.wait_for_timeout(200)
        R['3 défaut = ancienne règle']=await pg.evaluate("[contractStatus(10,10),contractStatus(10.2,10),contractStatus(10.5,10),contractStatus(11,10),contractStatus(11.5,10)]")
        await pg.fill('input[data-succ="okP"]','0.5'); await pg.dispatch_event('input[data-succ="okP"]','change'); await pg.wait_for_timeout(100)
        R['3b okP 0,5']=await pg.evaluate("[contractStatus(10.5,10),contractStatus(11,10), succTxt().okD]")
        await pg.click('[data-action="succMode"][data-v="pct"]'); await pg.wait_for_timeout(150)
        await pg.fill('input[data-succ="okPct"]','5'); await pg.dispatch_event('input[data-succ="okPct"]','change'); await pg.wait_for_timeout(100)
        await pg.fill('input[data-succ="nearPct"]','12'); await pg.dispatch_event('input[data-succ="nearPct"]','change'); await pg.wait_for_timeout(100)
        R['4 mode %']=await pg.evaluate("[contractStatus(20,20),contractStatus(21,20),contractStatus(22,20),contractStatus(23,20), [...document.querySelectorAll('#main .legend span')].slice(0,3).map(s=>s.innerText)]")
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(200)
        R['4b légende de la leçon']=await pg.evaluate("[...document.querySelectorAll('.legend span, #courseLegend span')].map(s=>s.innerText).filter(t=>/près|écart/.test(t))")
        # --- réglages élèves (enseignant)
        await pg.evaluate("go('params','eleves')"); await pg.wait_for_timeout(200)
        await pg.uncheck('input[data-elv="lang"]'); await pg.dispatch_event('input[data-elv="lang"]','change')
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        R['5 QR : réglages élèves + réussite + grilles']=await pg.evaluate(f"(p=>[p.set.el, p.set.su && p.set.su.mode, Object.keys(p.set.cn.rg||{{}}).length])({pkt})")
        # --- classe démo
        await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(200)
        R['6 encadré démo']=await pg.evaluate("!!document.querySelector('.demo-box [data-action=\"demoDel\"]')")
        await pg.click('.demo-box [data-action="demoDel"]'); await pg.wait_for_timeout(200)
        await pg.click('#modalRoot .btn.danger, #modalRoot .btn.primary'); await pg.wait_for_timeout(250)
        R['6b après suppression']=await pg.evaluate("[S.classes.map(k=>k.name), S.classes.some(k=>k.demo), (S.history||[]).length, !!document.querySelector('.demo-box')]")
        await pg.evaluate("go('params','donnees')"); await pg.wait_for_timeout(200)
        await pg.click('[data-action="classDemo"]'); await pg.wait_for_timeout(250)
        R['6c remise']=await pg.evaluate("S.classes.filter(k=>k.demo).length")
        # --- tablette élève
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); persist(); go('home')"); await pg2.wait_for_timeout(200)
        R['7 bandeau élève']=await pg2.evaluate("[...document.querySelectorAll('#tbNav .btn')].map(b=>b.innerText.trim())")
        await pg2.click('#tbNav [data-view="reglEl"]'); await pg2.wait_for_timeout(200)
        R['7b réglages proposés']=await pg2.evaluate("[...document.querySelectorAll('#main .opt-l, #main .rg-sw b')].map(e=>e.innerText)")
        await pg2.click('[data-action="fszSet"][data-v="2"]'); await pg2.wait_for_timeout(100)
        await pg2.click('[data-action="voiceEl"]'); await pg2.wait_for_timeout(100)
        R['7c taille + écoute']=await pg2.evaluate("[document.body.classList.contains('fs2'), getComputedStyle(document.querySelector('#main')).fontSize, !!document.querySelector('#tbNav [data-action=\"listen\"]')]")
        await pg2.click('#main [data-action="switchRole"]'); await pg2.wait_for_timeout(250)
        R['7d mode enseignant demande le code']=await pg2.evaluate("!!document.querySelector('#modalRoot') && /code/i.test(document.querySelector('#modalRoot').innerText)")
        await pg2.evaluate("closeModal(); S.cnSid=runners()[0].id; persist(); go('carnet')"); await pg2.wait_for_timeout(200)
        R['8 carnet élève : grilles reçues']=await pg2.evaluate("[...document.querySelectorAll('.cn-ress .opt-l')].map(e=>e.innerText).slice(0,4)")
        R['erreurs']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
