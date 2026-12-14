import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1280,900,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); persist(); go('home')"); await pg.wait_for_timeout(300)
            R[tag+' sans leçon']=await pg.evaluate("[[...document.querySelectorAll('.ck-miss li')].map(x=>x.querySelector('b').innerText+' → '+x.querySelector('.btn').innerText), !!document.querySelector('.cockpit .tabs'), !!document.querySelector('.ck-list')]")
            R[tag+' version/auteurs visibles accueil']=await pg.evaluate("[getComputedStyle(document.getElementById('app-version')).display, getComputedStyle(document.getElementById('signature')).display, getComputedStyle(document.getElementById('app-version')).position]")
            R[tag+' viewport']=await pg.evaluate("document.querySelector('meta[name=viewport]').content")
            R[tag+' onglets espacés']=await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#profNav .pn')].map(x=>x.getBoundingClientRect()); return b.slice(1).map((r,i)=>Math.round(r.left-b[i].right))})()")
            if tag=="tab": await pg.screenshot(path="/tmp/t161_home0.png")
            await pg.evaluate("const p=cyclePlan()[0]; p.date=todayKey(); p.items=['course:'+S.settings.courses[0].id]; persist(); render()"); await pg.wait_for_timeout(300)
            R[tag+' avec leçon']=await pg.evaluate("[[...document.querySelectorAll('.ck-miss li')].map(x=>x.querySelector('b').innerText+' → '+x.querySelector('.btn').innerText), (document.querySelector('.ck-ok')||{}).innerText, [...document.querySelectorAll('.ck-ready .btn')].map(x=>x.innerText)]")
            await pg.evaluate("cls().students.forEach(s=>s.vma=s.vma||12); persist(); render()"); await pg.wait_for_timeout(200)
            R[tag+' tout prêt']=await pg.evaluate("[document.querySelectorAll('.ck-miss li').length, (document.querySelector('.ck-ok')||{}).innerText]")
            if tag=="tab": await pg.screenshot(path="/tmp/t161_home.png")
            await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(200)
            R[tag+' version masquée ailleurs']=await pg.evaluate("[getComputedStyle(document.getElementById('app-version')).display, getComputedStyle(document.getElementById('signature')).display]")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
