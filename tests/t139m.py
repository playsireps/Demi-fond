import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]
        for w,h in [(390,844),(768,1024)]:
            pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1200)
            await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('home')"); await pg.wait_for_timeout(300)
            nav=await pg.evaluate("[document.documentElement.scrollWidth>innerWidth+1, [...document.querySelectorAll('#profNav .pn')].some(x=>x.getBoundingClientRect().right>innerWidth+1)]")
            await pg.evaluate("go('carnetcfg','carnet')"); await pg.wait_for_timeout(300)
            cfg=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.evaluate("CN().imp={wu:false,crs:false,test:false,jeu:false,bil:false}; const pk=JSON.stringify(seancePacket('')); S.role='eleve'; applySeance(JSON.parse(pk)); S.cnSid=runners()[0].id; const D=cnStu(S.cnSid),P=plOf(D); P.wu.s=[['Marche active','',120]]; P.c=[{ty:'dur',p:[{dur:'3:00',pct:'85',rest:'1:00'}]}]; P.t={id:'cooper',res:'1200'}; P.j={id:'loups'}; P.b=['ana']; persist(); go('carnet')"); await pg.wait_for_timeout(400)
            car=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
            await pg.screenshot(path=f"/tmp/t139m_{w}.png", full_page=False)
            await pg.evaluate("document.querySelector('.pl-c').scrollIntoView()"); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f"/tmp/t139m_{w}_c.png")
            print(w,'nav/onglets',nav,'carnetcfg',cfg,'carnet élève',car)
        print('erreurs',errs); await b.close()
asyncio.run(main())
