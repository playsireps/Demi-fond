import asyncio,base64,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1280,"height":900}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const k=makeDemoClass(S.settings.courses.find(c=>c.type!=='dist'), S.settings.courses.find(c=>c.type==='dist')); S.classes.push(k); S.currentClassId=k.id; bindSettings&&bindSettings(); persist(); go('home')")
        await pg.wait_for_timeout(500)
        print(await pg.evaluate("S.settings.courses.filter(c=>hasData(cls(),c.id)).map(c=>c.name+' '+c.type)"))
        data=await pg.evaluate("""(async()=>{const bl=buildResultsPdf(); if(!bl) return ''; const buf=await bl.arrayBuffer(); let s=''; const u=new Uint8Array(buf); for(let i=0;i<u.length;i++) s+=String.fromCharCode(u[i]); return btoa(s);})()""")
        open('/tmp/t172.pdf','wb').write(base64.b64decode(data)); print('pdf', len(data), 'erreurs', errs)
        await b.close()
asyncio.run(main())
