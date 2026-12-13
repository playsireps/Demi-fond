import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1280,900,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
            await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; const W=W_(); W.mode='impose'; if(!W.list.length){W.list.push(Object.assign({},WU_SUGG[0],{id:'w1'}));}
              cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); const p=cyclePlan()[0]; p.date=todayKey(); p.items=['warm:'+W.list[0].id,'course:'+S.settings.courses[0].id]; p.ok=true; persist(); go('course','')""")
            await pg.wait_for_timeout(400)
            hd0=await pg.evaluate("JSON.stringify(race())")
            R[tag+' tuile']=await pg.evaluate("[...document.querySelectorAll('.course-picker .lp-course')].map(x=>x.innerText.replace(/\\n/g,' · '))")
            await pg.click(".wu-tile"); await pg.wait_for_timeout(300)
            R[tag+' écran']=await pg.evaluate("[(document.querySelector('.wu-chr h2')||{}).innerText,(document.querySelector('.wu-step')||{}).innerText,(document.querySelector('.wu-ex')||{}).innerText,(document.querySelector('#wuClock')||{}).innerText,[...document.querySelectorAll('.wu-list li')].length, document.querySelector('.wu-tile').getAttribute('aria-pressed')]")
            await pg.click("[data-action=wuCtl][data-v=play]"); await pg.wait_for_timeout(2300)
            R[tag+' après 2 s']=await pg.evaluate("[document.querySelector('#wuClock').innerText, document.querySelector('#wuBar').style.width, document.querySelector('[data-v=play]').innerText]")
            await pg.click("[data-action=wuCtl][data-v=next]"); await pg.wait_for_timeout(400)
            R[tag+' suivant']=await pg.evaluate("[document.querySelector('.wu-step').innerText, document.querySelector('.wu-ex').innerText, document.querySelector('#wuClock').innerText]")
            await pg.click("[data-action=wuCtl][data-v=prev]"); await pg.wait_for_timeout(400)
            R[tag+' précédent']=await pg.evaluate("document.querySelector('.wu-step').innerText")
            # passage automatique à l'exercice suivant
            await pg.evaluate("const T=wuChrSt(); const st=wuChrSteps(wuChrW()); T.acc=(st[0].d-1.2)*1000; T.t0=Date.now(); T.cur=0;"); await pg.wait_for_timeout(1800)
            R[tag+' bascule auto']=await pg.evaluate("document.querySelector('.wu-step').innerText")
            if tag=="tab": await pg.screenshot(path="/tmp/t148_wu.png")
            else: await pg.screenshot(path="/tmp/t148_wu_tel.png")
            await pg.evaluate("const T=wuChrSt(); T.acc=(wuChrDur(wuChrW())-0.8)*1000; T.t0=Date.now();"); await pg.wait_for_timeout(1500)
            R[tag+' fin']=await pg.evaluate("[(document.querySelector('.wu-ex')||{}).innerText,[...document.querySelectorAll('.wu-chr .btn')].map(x=>x.innerText)]")
            R[tag+' données de course inchangées']=await pg.evaluate("JSON.stringify(race())")==hd0
            await pg.click(".wu-chr [data-action=selCourse]"); await pg.wait_for_timeout(400)
            R[tag+' retour course']=await pg.evaluate("[ui.wuOn, !!document.querySelector('.wu-chr'), !!document.querySelector('.lp-course[aria-pressed=true]:not(.wu-tile)')]")
            # mode au choix
            await pg.evaluate("W_().mode='choix'; persist(); render()"); await pg.click(".wu-tile"); await pg.wait_for_timeout(300)
            R[tag+' au choix']=await pg.evaluate("[document.querySelector('.wu-ex').innerText,(document.querySelector('.wu-cue')||{}).innerText,document.querySelector('#wuClock').innerText]")
            # depuis le programme de la leçon
            await pg.evaluate("W_().mode='impose'; ui.wuOn=false; persist(); render()"); await pg.click(".lec-prog [data-action=wuChr]"); await pg.wait_for_timeout(300)
            R[tag+' lien du programme']=await pg.evaluate("!!document.querySelector('.wu-chr')")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
