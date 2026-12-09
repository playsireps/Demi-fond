import asyncio, json
from playwright.async_api import async_playwright
async def run(port, views):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":768})
        cdp=await pg.context.new_cdp_session(pg); await cdp.send("Emulation.setCPUThrottlingRate",{"rate":6})
        await pg.goto(f"http://localhost:{port}/index.html"); await pg.wait_for_timeout(2500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        out={}
        for v,s in views:
            ms=await pg.evaluate(f"""(()=>{{const t=[];for(let i=0;i<5;i++){{const a=performance.now(); go({json.dumps(v)},{json.dumps(s)}); t.push(performance.now()-a);}} t.sort((x,y)=>x-y); return +t[2].toFixed(1);}})()""")
            out[f"{v}/{s}"]=ms
        await b.close(); return out
async def main():
    a=await run(8783,[("menu",None),("prep","courses"),("course",None),("bilans","synthese")])
    b=await run(8784,[("home",None),("uni","evalue"),("params",None),("prep","courses"),("course",None),("bilans","synthese")])
    print(json.dumps({"8.0.2 (ms, médiane, CPU ÷6)":a,"8.1.0-alpha":b},ensure_ascii=False))
asyncio.run(main())
