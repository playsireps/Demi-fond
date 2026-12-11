import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"; TAG=sys.argv[2] if len(sys.argv)>2 else "a"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        for w,h,an in [(1024,768,False),(1024,768,True),(390,844,False)]:
            pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1300)
            await pg.evaluate(f"""closeModal(); S.role='prof'; ui.unlocked=true; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); const s=runners()[0]; ctRace().att.c={{min:85,max:85}}; race().targets=race().targets||{{}}; race().targets[s.id]=Array(c.periods.length).fill(90); persist(); ui.animer={'true' if an else 'false'}; go('course')""")
            await pg.wait_for_timeout(600)
            R[f'{w} animer={an}']=await pg.evaluate("[...document.querySelectorAll('.bal-tile')].slice(0,2).map(t=>({texte:t.innerText.replace(/\\n/g,' ⏎ '), boutons:[...t.querySelectorAll('button')].map(x=>x.title||x.innerText), deborde:[...t.querySelectorAll('*')].some(e=>{const r=e.getBoundingClientRect(),q=t.getBoundingClientRect();return r.width&&(r.right>q.right+1||r.bottom>q.bottom+1)}), cote:[...t.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect(),q=t.getBoundingClientRect();return r.width&&(r.right>q.right+1||r.bottom>q.bottom+1)}).map(e=>e.className||e.tagName).slice(0,6)}))")
            await pg.screenshot(path=f"/tmp/t140_{TAG}_{w}_{an}.png")
        R['pénalités']=await pg.evaluate("[PENS().map(x=>x.k+':'+x.l+':'+(x.on!==false)), FLAGS.map(f=>f[0]+':'+f[1])]")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
