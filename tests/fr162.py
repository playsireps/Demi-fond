import asyncio,json
from playwright.async_api import async_playwright
SCAN="""(()=>{const out=new Set();const w=document.createTreeWalker(document.querySelector('#main'),NodeFilter.SHOW_TEXT,null);let n;while(n=w.nextNode()){const p=n.parentElement; if(p&&p.closest('script,style'))continue; const t=n.nodeValue.trim(); if(t && /[a-zà-ÿ]{3}/i.test(t) && /[éèàùçêâîôû]|\\b(le|la|les|de|du|des|en|sur|avec|ton|ta|tes|mon|ma|mes|je|tu|pas|une|un|et|ou)\\b/i.test(t)) out.add(t.slice(0,220));} return [...out]})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1280,"height":900})
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; CN().on=true; CN().imp={crs:false,bil:false,wu:false}; CN().les=true; CN().fc=true;
              cyclePlan().forEach(q=>{if(q.date===todayKey())q.date='';}); const p=cyclePlan()[0]; p.date=todayKey(); p.items=['course:'+S.settings.courses[0].id];
              const pk=JSON.stringify(seancePacket('')); S.role='eleve'; applySeance(JSON.parse(pk)); S.tabletSel=runners().slice(0,1).map(s=>s.id); S.lang='en'; persist(); go('epsAvant')""")
        await pg.wait_for_timeout(500); a=await pg.evaluate(SCAN)
        await pg.evaluate("const D=cnStu(epsMe().id); const P=plOf(D); P.c=[{n:'',ty:'dist',p:[{dist:400,pct:85,rest:'0:30'}]}]; P.wu.s=[['Montées de genoux','x',30]]; D.okP=true; persist(); render()"); await pg.wait_for_timeout(400); a+=await pg.evaluate(SCAN)
        await pg.evaluate("go('epsPendant')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("go('epsSolo')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("soloSt().i=1; render()"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("soloSt().i=9; render()"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("go('epsCoureur')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("go('epsApres')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("CN().imp={}; persist(); go('epsAvant')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("CN().imp={crs:true}; persist(); go('epsSolo')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("CN().imp={crs:false}; cnStu(epsMe().id).pl.c=[]; cnStu(epsMe().id).pl.wu.s=[]; persist(); go('epsSolo')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        await pg.evaluate("cnStu(epsMe().id).okP=false; persist(); go('epsAvant')"); await pg.wait_for_timeout(300); a+=await pg.evaluate(SCAN)
        print(json.dumps(sorted(set(a)),ensure_ascii=False,indent=0))
        await b.close()
asyncio.run(main())
