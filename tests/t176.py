import asyncio,json,sys,base64
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1280,"height":900}, accept_downloads=True); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1000)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; persist(); go('bilans','synthese')"); await pg.wait_for_timeout(300)
        R['courses avec données']=await pg.evaluate("S.settings.courses.filter(c=>hasData(cls(),c.id)).map(c=>c.name+' : '+raceDay(cls(),c.id))")
        await pg.evaluate("const cs=S.settings.courses.filter(c=>hasData(cls(),c.id)); cs.forEach((c,i)=>{cls().races[c.id].day=i? '2026-12-12':'2026-12-12';}); persist()")
        R['jour de la fiche']=await pg.evaluate("sessionDay()")
        data=await pg.evaluate("""(async()=>{const bl=buildResultsPdf(); const buf=await bl.arrayBuffer(); let s=''; const u=new Uint8Array(buf); for(let i=0;i<u.length;i++) s+=String.fromCharCode(u[i]); return btoa(s);})()""")
        open('/tmp/t176a.pdf','wb').write(base64.b64decode(data))
        await pg.evaluate("const cs=S.settings.courses.filter(c=>hasData(cls(),c.id)); if(cs[1]) cls().races[cs[1].id].day='2026-12-05'; persist()")
        data=await pg.evaluate("""(async()=>{const bl=buildResultsPdf(); const buf=await bl.arrayBuffer(); let s=''; const u=new Uint8Array(buf); for(let i=0;i<u.length;i++) s+=String.fromCharCode(u[i]); return btoa(s);})()""")
        open('/tmp/t176b.pdf','wb').write(base64.b64decode(data))
        await pg.evaluate("download=(n)=>{window._dl=n;}; exportPdf()"); await pg.wait_for_timeout(500)
        R['nom du fichier PDF']=await pg.evaluate("window._dl")
        await pg.evaluate("delete cls().races[S.settings.courses.filter(c=>hasData(cls(),c.id))[0].id].day; cls().races[S.settings.courses.filter(c=>hasData(cls(),c.id))[0].id].chrono.startedAt=new Date(2026,11,10,10,0).getTime(); persist()")
        R['sans jour enregistré, d après le départ']=await pg.evaluate("raceDay(cls(), S.settings.courses.filter(c=>hasData(cls(),c.id))[0].id)")
        await pg.evaluate("go('course'); ui.animer=true; chronoAction('reset')"); await pg.wait_for_timeout(300)
        await pg.evaluate("launch(Date.now())"); await pg.wait_for_timeout(200)
        R['lancement → jour du cours']=await pg.evaluate("race().day")
        print(json.dumps(R,ensure_ascii=False,indent=1)); print("erreurs →",errs); await b.close()
asyncio.run(main())
