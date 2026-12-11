import asyncio,json,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('home')"); await pg.wait_for_timeout(300)
        R['en-tête enseignant']=await pg.evaluate("[...document.querySelectorAll('#tbNav button')].map(x=>x.innerText)")
        await pg.click("#tbNav [data-sub=params]"); await pg.wait_for_timeout(300)
        R['réglages : application']=await pg.evaluate("[...document.querySelectorAll('.uni-ref')][0].querySelectorAll('.pm-btn').length")
        R['réglages : pédagogiques']=await pg.evaluate("[...[...document.querySelectorAll('.uni-ref')][1].querySelectorAll('.pm-btn')].map(x=>x.childNodes[0].textContent)")
        out=[]
        for i in range(8):
            await pg.evaluate("go('uni','params')"); await pg.wait_for_timeout(200)
            await pg.evaluate(f"[...document.querySelectorAll('.uni-ref')][1].querySelectorAll('.pm-btn')[{i}].click()"); await pg.wait_for_timeout(300)
            out.append(await pg.evaluate("ui.view+'/'+ui.sub+(ui.view==='home'?':'+ui.ckTab:'')+(ui.pisteOpen&&ui.sub==='prog'?':piste':'')"))
        R['liens']=out
        await pg.evaluate("go('course'); ui.animer=true; render()"); await pg.wait_for_timeout(300)
        R['Animer : contraste gardé']=await pg.evaluate("!!document.querySelector('#animerHead [data-action=hcToggle]')")
        await pg.evaluate("ui.animer=false; const pk=JSON.stringify(seancePacket('')); S.role='eleve'; applySeance(JSON.parse(pk)); persist(); go('reglEl')"); await pg.wait_for_timeout(300)
        R['élève : réglages']=await pg.evaluate("[...document.querySelectorAll('#main h2')].map(x=>x.innerText)")
        R['élève : taille du texte et contraste']=await pg.evaluate("[!!document.querySelector('[data-action=fszSet]'), !!document.querySelector('[data-action=hcToggle]')]")
        sid=await pg.evaluate("runners()[1].id")
        await pg.select_option("#rgCnPick", sid); await pg.wait_for_timeout(200)
        R['carnet choisi']=await pg.evaluate(f"S.cnSid==='{sid}'")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
