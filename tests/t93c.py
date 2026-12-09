import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); ctx=await b.new_context(viewport={"width":1024,"height":1366}); pg=await ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8789/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('prep','warm')"); await pg.wait_for_timeout(200)
        R['0 onglet']=await pg.evaluate("[...document.querySelectorAll('.sect-tabs button, [data-action=\"go\"][data-sub=\"warm\"]')].map(b=>b.innerText).filter(t=>/chauff/.test(t))")
        R['1 suggestions']=await pg.evaluate("[...document.querySelectorAll('[data-action=\"wSug\"]')].map(b=>b.innerText.split('\\n')[0])")
        await pg.click('[data-action="wSug"][data-id="eps15"]'); await pg.wait_for_timeout(150)
        await pg.click('[data-action="wSug"][data-id="express"]'); await pg.wait_for_timeout(150)
        R['2 liste']=await pg.evaluate("W_().list.map(w=>[w.t, wDur(w)])")
        await pg.fill('#wxT','Montées de genoux en cercle'); await pg.fill('#wxC','En cercle, 20 s par élève'); await pg.click('[data-action="wxAdd"]'); await pg.wait_for_timeout(150)
        wid=await pg.evaluate("W_().list[1].id"); xid=await pg.evaluate("W_().ex[0].id")
        await pg.select_option(f'select[data-wadd="{wid}"]', xid); await pg.wait_for_timeout(150)
        await pg.fill(f'input[data-wsd="{wid}|0"]','45'); await pg.dispatch_event(f'input[data-wsd="{wid}|0"]','change'); await pg.wait_for_timeout(150)
        R['3 exercice perso + durée']=await pg.evaluate(f"wFind('{wid}').it")
        await pg.click(f'[data-action="wImp"][data-id="{wid}"]'); await pg.wait_for_timeout(100)
        R['4 imposé']=await pg.evaluate("wImposed().t")
        pk=await pg.evaluate("JSON.stringify(wuPacket())")
        R['4b paquet imposé']=json.loads(pk)['m'], [x[0] for x in json.loads(pk)['L'][0]['s']]
        # séquence : catégorie
        await pg.evaluate("go('prep','prog')"); await pg.wait_for_timeout(150)
        await pg.click('[data-action="pgAdd"][data-i="0"][data-c="warm"]'); await pg.wait_for_timeout(150)
        R['5 séquence : choix échauffement']=await pg.evaluate("[...document.querySelectorAll('.pg-pick .pg-chip')].map(b=>b.innerText)")
        R['5b lien régler']=await pg.evaluate("(b=>[b.dataset.action,b.dataset.c])(document.querySelector('.pg-pick [data-action=pgCfg]'))")
        await pg.evaluate("document.querySelector('.pg-pick .pg-chip').click()"); await pg.wait_for_timeout(100)
        R['5c ajouté à S1']=await pg.evaluate("cyclePlan()[0].items.filter(x=>/^warm:/.test(x)).map(x=>progLabel(x))")
        R['5d jeu enregistré classé en Jeux']=await pg.evaluate("pgCat('course:'+((S.settings.courses.find(c=>c.game)||{}).id||'x'))")
        # mode choix
        await pg.evaluate("go('prep','warm')"); await pg.wait_for_timeout(100)
        await pg.click('[data-action="wMode"][data-v="choix"]'); await pg.wait_for_timeout(150)
        await pg.uncheck(f'input[data-wpick="{wid}"]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action="wSug"][data-id="jeu"]'); await pg.wait_for_timeout(150)
        R['6 paquet choix']=await pg.evaluate("(p=>[p.m, p.L.map(w=>w.t)])(wuPacket())")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await ctx.new_page(); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.goto("http://localhost:8789/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pkt}); S.cnSid=runners()[0].id; persist(); go('carnet')"); await pg2.wait_for_timeout(200)
        R['7 carnet élève : choix']=await pg2.evaluate("[...document.querySelectorAll('[data-action=\"cnWarm\"]')].map(b=>b.innerText)")
        await pg2.click('[data-action="cnWarm"]'); await pg2.wait_for_timeout(150)
        R['7b étapes affichées']=await pg2.evaluate("document.querySelectorAll('.wu-steps li').length")
        rp=await pg2.evaluate("JSON.stringify(resultsPacket().pkt)")
        await pg.evaluate(f"applyResults({rp})")
        sid=await pg2.evaluate("S.cnSid")
        R['8 enseignant lit le choix']=await pg.evaluate(f"(()=>{{const d=document.createElement('div'); d.innerHTML=cnViewHtml('{sid}'); return d.querySelector('.cn-v').innerText}})()")
        # imposé côté élève
        await pg.evaluate("go('prep','warm')"); await pg.click('[data-action="wMode"][data-v="impose"]'); await pg.wait_for_timeout(100)
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        await pg2.evaluate(f"applySeance({pkt}); go('carnet')"); await pg2.wait_for_timeout(150)
        R['9 carnet élève : imposé']=await pg2.evaluate("(document.querySelector('.wu-steps')||{}).parentElement && document.querySelector('.wu-steps').parentElement.querySelector('.ck-sub').innerText")
        R['erreurs']=errs; await b.close()
try: asyncio.run(main())
finally:
    for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
