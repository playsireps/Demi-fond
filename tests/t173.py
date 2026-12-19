import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
HDR="[...document.querySelectorAll('.stu-t thead th')].map(x=>x.innerText.split('\\n')[0].trim())"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for vw,vh,tag in [(1024,768,"tab"),(390,844,"tel")]:
            pg=await b.new_page(viewport={"width":vw,"height":vh}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1200)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; STC().grp=true; cls().appelOk=null; ui.stuFocus=''; ui.stuAll=false; persist(); go('prep','eleves')"); await pg.wait_for_timeout(400)
            R[tag+' colonnes']=await pg.evaluate(HDR)
            R[tag+' 1re ligne']=await pg.evaluate("document.querySelector('.stu-t tbody td.stk1').innerText")
            await pg.evaluate("document.querySelector('.tablewrap').scrollLeft=600"); await pg.wait_for_timeout(200)
            R[tag+' figée après défilement (x, largeur)']=await pg.evaluate("[Math.round(document.querySelector('.stu-t tbody td.stk1').getBoundingClientRect().left-document.querySelector('.tablewrap').getBoundingClientRect().left), Math.round(document.querySelector('.stu-t tbody td.stk1').getBoundingClientRect().width)]")
            await pg.click("[data-action=appelOk][data-v='1']"); await pg.wait_for_timeout(300)
            R[tag+' appel fait']=await pg.evaluate("["+HDR+", document.querySelector('.stu-t tbody .pres-c').innerText, Math.round(document.querySelector('.stu-t thead .pres-c').getBoundingClientRect().width)]")
            if tag=="tab": await pg.evaluate("scrollTo(0, document.querySelector('.stu-t').getBoundingClientRect().top+pageYOffset-160)"); await pg.screenshot(path="/tmp/t173_appel.png")
            await pg.click(".stu-console [data-action=stuFocus][data-k=vma]"); await pg.wait_for_timeout(300)
            R[tag+' régler VMA']=await pg.evaluate("["+HDR+", (document.querySelector('.stu-focus')||{}).innerText]")
            await pg.click(".stu-console [data-action=stuFocus][data-k=att]"); await pg.wait_for_timeout(300)
            R[tag+' régler attendus']=await pg.evaluate(HDR)
            if tag=="tel": await pg.screenshot(path="/tmp/t173_att_tel.png")
            await pg.click(".stu-console [data-action=stoOpen][data-k=grp]"); await pg.wait_for_timeout(300)
            R[tag+' régler groupes']=await pg.evaluate("["+HDR+", !!document.querySelector('.stu-console .lec-det')]")
            await pg.click(".stu-focus [data-action=stuFocus]"); await pg.wait_for_timeout(300)
            R[tag+' tout afficher']=await pg.evaluate(HDR)
            await pg.click("[data-action=appelOk][data-v='0']"); await pg.wait_for_timeout(300)
            R[tag+' modifier appel']=await pg.evaluate("[!!document.querySelector('select[data-stat]'), !!document.querySelector('.pres-c')]")
            await pg.click(".stu-console [data-action=stuAll]"); await pg.wait_for_timeout(300)
            R[tag+' relecture']=await pg.evaluate("["+HDR+".slice(0,3), !!document.querySelector('input[data-field=nom]')]")
            await pg.click(".stu-console [data-action=stuAll]"); await pg.wait_for_timeout(200)
            await pg.click("[data-action=addStudent]"); await pg.wait_for_timeout(300)
            R[tag+' nouvel élève : noms saisissables']=await pg.evaluate("!!document.querySelector('input[data-field=prenom]')")
            R[tag+' débordement page']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.close()
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
