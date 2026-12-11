import asyncio,json
from playwright.async_api import async_playwright
SCAN="""(()=>{const out=new Set();const w=document.createTreeWalker(document.querySelector('#main'),NodeFilter.SHOW_TEXT,null);let n;while(n=w.nextNode()){const t=n.nodeValue.trim(); if(t && /[a-zà-ÿ]{3}/i.test(t) && /\\b(le|la|les|de|du|des|à|en|sur|avec|toutes|balise|balises|réussies|avances|retards|arrêts|signal|série|passage|arrivé|élève|pénalités|bonus|résultats|projet|attendu|pas)\\b/i.test(t)) out.add(t.slice(0,220));} return [...out]})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1280,"height":900})
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const c=S.settings.courses[0]; S.currentCourseId=c.id; c.type='time'; c.bal=true; c.balT=60; balSeries(c,360); persist()")
        pk=await pg.evaluate("JSON.stringify(seancePacket(''))")
        await pg.evaluate(f"S.role='eleve'; applySeance({pk}); S.tabletSel=runners().slice(0,4).map(s=>s.id); S.lang='en'; const r=race(); r.chrono.status='paused'; r.chrono.acc=400; bumpBal(runners()[0].id,0,'ba',1); persist(); go('bilans','synthese')"); await pg.wait_for_timeout(600)
        a=await pg.evaluate(SCAN)
        await pg.evaluate("go('course')"); await pg.wait_for_timeout(500)
        a+=await pg.evaluate(SCAN)
        print(json.dumps(sorted(set(a)),ensure_ascii=False,indent=0))
        await b.close()
asyncio.run(main())
