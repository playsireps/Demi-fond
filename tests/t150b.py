import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1280,900,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; persist(); go('home')"); await pg.wait_for_timeout(400)
            R[tag+' accueil : classe']=await pg.evaluate("[(document.querySelector('.ck-cls h2')||{}).innerText, document.querySelectorAll('.ck-cls .class-chip').length, !!document.querySelector('.cls-man')]")
            await pg.click(".cls-man summary"); await pg.wait_for_timeout(300)
            R[tag+' gestion des classes']=await pg.evaluate("[...document.querySelectorAll('.cls-man .btn')].map(x=>x.innerText)")
            if tag=="tab": await pg.screenshot(path="/tmp/t150_home.png")
            await pg.evaluate("go('prep','eleves')"); await pg.wait_for_timeout(400)
            R[tag+' élèves : lignes']=await pg.evaluate("[...document.querySelectorAll('.stu-console .lec-step b')].map(x=>x.innerText)")
            R[tag+' classe en grand, sans pastilles']=await pg.evaluate("[(document.querySelector('.cls-big .cls-n')||{}).innerText, document.querySelectorAll('.sect-head .class-chip').length, getComputedStyle(document.querySelector('.cls-big .cls-n')).fontSize]")
            await pg.evaluate("if(!stoOn('grp')){STC().grp=true;persist();render();}"); await pg.click("[data-action=stoOpen][data-k=grp]"); await pg.wait_for_timeout(300)
            R[tag+' détail groupes ouvert']=await pg.evaluate("!!document.querySelector('.stu-console .lec-det')")
            await pg.click(".stu-console [data-action=stuFocus][data-k=pres]"); await pg.wait_for_timeout(300)
            R[tag+' faire l appel → tableau']=await pg.evaluate("Math.round(document.querySelector('.stu-focus').getBoundingClientRect().top)")
            if tag=="tab":
                await pg.evaluate("scrollTo(0,0)"); await pg.screenshot(path="/tmp/t150_eleves.png")
            else:
                await pg.evaluate("scrollTo(0,0)"); await pg.screenshot(path="/tmp/t150_eleves_tel.png")
            await pg.evaluate("go('prep','lecon')"); await pg.wait_for_timeout(300)
            R[tag+' leçon : onglets']=await pg.evaluate("document.querySelectorAll('#main .tabs').length")
            await pg.evaluate("go('prep','warm')"); await pg.wait_for_timeout(300)
            R[tag+' échauffement : onglets / retour']=await pg.evaluate("[document.querySelectorAll('#main .tabs').length, (document.querySelector('[data-view=prep][data-sub=lecon].primary')||{}).innerText]")
            await pg.click("[data-view=prep][data-sub=lecon].primary"); await pg.wait_for_timeout(300)
            R[tag+' retour']=await pg.evaluate("[ui.view,ui.sub]")
            for v,sb in [["projet","contrats"],["prep","obs"],["prep","courses"],["prep","piste"]]:
                await pg.evaluate(f"go('{v}','{sb}')"); await pg.wait_for_timeout(250)
                R[tag+' '+sb]=await pg.evaluate("[document.querySelectorAll('#main .tabs').length, !!document.querySelector('[data-view=prep][data-sub=lecon].primary'), !!document.querySelector('.cls-big')]")
            await pg.evaluate("go('carnetcfg','carnet')"); await pg.wait_for_timeout(400)
            R[tag+' carnet : lignes']=await pg.evaluate("[...document.querySelectorAll('.cn-rec .lec-step')].map(x=>x.querySelector('b').innerText+' — '+x.querySelector('.hint').innerText)")
            for to in ["cnA-imp","cnA-avant","cnA-fin","cnA-inap","cnA-pv"]:
                await pg.evaluate("scrollTo(0,0)"); await pg.click(f"[data-action=jumpTo][data-to={to}]"); await pg.wait_for_timeout(200)
                R[tag+' saut '+to]=await pg.evaluate(f"Math.round(document.getElementById('{to}').getBoundingClientRect().top)")
            if tag=="tab":
                await pg.evaluate("scrollTo(0,0)"); await pg.screenshot(path="/tmp/t150_carnet.png")
            await pg.evaluate("go('course','')"); await pg.wait_for_timeout(300)
            R[tag+' chrono : classe']=await pg.evaluate("[(document.querySelector('.cls-big .cls-n')||{}).innerText, document.querySelectorAll('.sect-head .class-chip').length]")
            await pg.click(".cls-big [data-view=home]"); await pg.wait_for_timeout(300)
            R[tag+' changer de classe → accueil']=await pg.evaluate("ui.view")
            R[tag+' débordement']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
