import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page()
        await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; go('course'); const c=race().chrono; c.status='running'; c.startedAt=Date.now(); c.acc=0;")
        res=[]
        for v,s in [("bilans","synthese"),("prep","courses"),("piliers","position"),("menu",None),("course",None)]:
            await pg.evaluate(f"go({json.dumps(v)},{json.dumps(s)})"); await pg.wait_for_timeout(600)
            res.append(await pg.evaluate("[ui.view, race().chrono.status, +elapsed().toFixed(1)]"))
        print(res); await b.close()
asyncio.run(main())
