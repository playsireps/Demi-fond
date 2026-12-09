import asyncio, json
from playwright.async_api import async_playwright
R={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8790/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.currentCourseId=S.settings.courses.find(c=>!c.bac&&c.type!=='dist').id; course().balT=0; course().ar=false; delete course().bal; persist(); go('prep','courses')")
        await pg.wait_for_timeout(200)
        q="(()=>({types:[...document.querySelectorAll('[data-action=\"courseType\"]')].map(b=>b.innerText.split(' ·')[0]+(b.getAttribute('aria-pressed')==='true'?'*':'')), balise:!!document.querySelector('#balT'), fce:!!document.querySelector('#fceMin'), ex:document.body.innerText.includes('Exemples de course'), gm:document.body.innerText.includes('Modèles de jeux'), bacBtn:!!document.querySelector('.panel [data-action=\"bacNew\"]'), save:!!document.querySelector('[data-action=\"cmSave\"]'), n:P().length}))()"
        R['1 durée fixe']=await pg.evaluate(q)
        await pg.click('[data-action="courseType"][data-v="bal"]'); await pg.wait_for_timeout(200)
        R['2 balise']=await pg.evaluate(q); R['2b signal']=await pg.evaluate("[course().bal, course().balT, !!document.querySelector('.fl.bal')||'(tuiles hors écran)']")
        await pg.fill('#balT','45'); await pg.dispatch_event('#balT','change'); await pg.wait_for_timeout(100)
        await pg.click('[data-action="courseType"][data-v="time"]'); await pg.wait_for_timeout(200)
        R['3 retour durée fixe']=[await pg.evaluate(q), await pg.evaluate("[course().balT, course()._balT]")]
        await pg.click('[data-action="courseType"][data-v="bal"]'); await pg.wait_for_timeout(200)
        R['3b balise retrouve 45 s']=await pg.evaluate("course().balT")
        R['4 paquet élève (cx)']=await pg.evaluate("(()=>{const pk=seancePacket(); return pk.set.cx[course().id]})()")
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(200)
        R['5 boutons ⏩⏪ en course']=await pg.evaluate("document.querySelectorAll('.fl.bal').length>0")
        await pg.evaluate("go('prep','courses')"); await pg.click('[data-action="courseType"][data-v="time"]'); await pg.wait_for_timeout(150)
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(200)
        R['5b durée fixe : pas de ⏩⏪']=await pg.evaluate("document.querySelectorAll('.fl.bal').length")
        await pg.evaluate("go('prep','courses')"); await pg.wait_for_timeout(150)
        await pg.click('[data-action="cmSave"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(document.querySelector('#modal input')&&1)"); 
        btn=await pg.query_selector('#modal .btn.primary, .modal .btn.primary')
        if btn: await btn.click(); await pg.wait_for_timeout(200)
        R['6 après enregistrement : modèles']=await pg.evaluate("[CM().length, document.querySelectorAll('[data-action=\"cmUse\"]').length]")
        R['erreurs']=errs; await b.close()
asyncio.run(main())
for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
