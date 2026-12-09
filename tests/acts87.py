import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        routes=await pg.evaluate("""(()=>{const R=[];Object.keys(SECT).forEach(k=>(SECT[k].tabs||[]).forEach(t=>R.push([t[2]||'',t[0]])));Object.keys(UNI).forEach(k=>R.push(['uni',k]));['eleves','secu','donnees','app'].forEach(s=>R.push(['params',s]));return R})()""")
        where={}
        for v,s in routes:
            try:
                await pg.evaluate(f"closeModal(); go({json.dumps(v)},{json.dumps(s)})"); await pg.wait_for_timeout(80)
                for a in await pg.evaluate("[...new Set([...document.querySelectorAll('[data-action]')].map(e=>e.dataset.action))]"):
                    where.setdefault(a,v+'/'+s)
            except Exception as e: errs.append(v+s+str(e)[:80])
        json.dump(where,open('/tmp/acts87.json','w'),ensure_ascii=False)
        print(len(routes),'routes',len(where),'actions; erreurs',errs[:5]); await b.close()
asyncio.run(main())
