import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1024,768,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1200)
            await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; if(!W_().list.length){W_().list.push(Object.assign({},WU_SUGG[0],{id:'w1'}));} cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); const p=cyclePlan()[0]; p.date=todayKey(); p.items=['warm:'+W_().list[0].id,'course:'+S.settings.courses[0].id,'course:'+S.settings.courses[1].id,'test:cooper']; p.pil=[CY().piliers[0].id]; race().chrono.status='idle'; persist(); go('prep','lecon')""")
            await pg.wait_for_timeout(400)
            R[tag+' leçon : lignes']=await pg.evaluate("[...document.querySelectorAll('.prog-card .lec-step')].map(x=>x.querySelector('b').innerText+' | '+[...x.querySelectorAll('button')].map(b=>b.innerText).join(','))")
            R[tag+' leçon : récap séparé']=await pg.evaluate("[document.querySelectorAll('section.lec-rec').length, document.querySelectorAll('.prog-card').length]")
            if tag=="tab": await pg.screenshot(path="/tmp/t167_lecon.png", full_page=True)
            await pg.click(".prog-card .lec-step:nth-child(3) [data-action=lecReg]"); await pg.wait_for_timeout(300)
            R[tag+' régler course 2']=await pg.evaluate("[ui.view,ui.sub,course().name]")
            await pg.evaluate("go('prep','lecon')"); await pg.wait_for_timeout(200)
            await pg.click(".prog-card .lec-step:nth-child(4) [data-action=lecReg]"); await pg.wait_for_timeout(300)
            R[tag+' régler test']=await pg.evaluate("[ui.view,ui.sub]")
            await pg.evaluate("S.currentCourseId=S.settings.courses[0].id; go('course')"); await pg.wait_for_timeout(500)
            R[tag+' chrono hors Animer']=await pg.evaluate("[!!document.querySelector('.course-picker'), !!document.querySelector('#animerBtn'), !!document.querySelector('.lec-chr'), !!document.querySelector('#tiles'), document.querySelectorAll('#tilesDemo > *').length, (document.querySelector('.chr-demo .btn.orange')||{}).innerText]")
            await pg.select_option("#demoSid", index=2); await pg.wait_for_timeout(300)
            R[tag+' exemple autre élève']=await pg.evaluate("(document.querySelector('#tilesDemo')||{}).innerText.split('\\n')[0]")
            if tag=="tab": await pg.screenshot(path="/tmp/t167_chrono.png")
            await pg.click("#dock [data-action=chrono][data-a=start]"); await pg.wait_for_timeout(4500)
            R[tag+' démarrer → Animer']=await pg.evaluate("[ui.animer, race().chrono.status, document.querySelectorAll('#tiles > *').length, !!document.querySelector('#animerHead .course-picker'), !!document.querySelector('.lec-strip')]")
            if tag=="tel":
                R[tel_k:='tel hauteurs']=await pg.evaluate("[Math.round(document.getElementById('dock').getBoundingClientRect().height), Math.round(document.querySelector('.lec-strip').getBoundingClientRect().height), Math.round(document.getElementById('tiles').getBoundingClientRect().height), getComputedStyle(document.getElementById('dkTools')||document.body).display]")
                await pg.screenshot(path="/tmp/t167_animer_tel.png")
                await pg.click("[data-action=dkToolsT]"); await pg.wait_for_timeout(300)
                R['tel outils affichés']=await pg.evaluate("getComputedStyle(document.getElementById('dkTools')).display")
                await pg.click(".lec-strip"); await pg.wait_for_timeout(300)
                R['tel bandeau ouvert']=await pg.evaluate("document.querySelector('.lec-strip').classList.contains('open')")
            else:
                await pg.screenshot(path="/tmp/t167_animer_tab.png")
            await pg.evaluate("chronoAction('pause')"); await pg.wait_for_timeout(200)
            await pg.click("[data-action=animerOff]"); await pg.wait_for_timeout(300)
            R[tag+' pause hors Animer : tuiles gardées']=await pg.evaluate("[race().chrono.status, !!document.querySelector('#tiles'), !!document.querySelector('.chr-demo')]")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
