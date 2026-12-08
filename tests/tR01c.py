import asyncio, sys, json
from playwright.async_api import async_playwright
JS = r"""(()=>{
 const L=runners(); const s=L[0];
 const c1=S.settings.courses[0];
 const c2={id:"testC2",name:"Course test 2",periods:JSON.parse(JSON.stringify(c1.periods)),rest:c1.rest};
 S.settings.courses.push(c2);
 const r1=raceFor(cls(),c1.id), r2=raceFor(cls(),c2.id);
 r1.counts[s.id]=c1.periods.map(()=>3); r2.counts[s.id]=c2.periods.map(()=>9);
 const h0=S.history.length; archive();
 const H=S.history.slice(0,S.history.length-h0).map(h=>({course:h.courseName, counts:(h.results.find(x=>x.sid===s.id)||{}).counts}));
 return H;})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page()
        await pg.goto(f"http://localhost:{sys.argv[1]}/index.html"); await pg.wait_for_timeout(1500)
        print(json.dumps(await pg.evaluate(JS),ensure_ascii=False)); await b.close()
asyncio.run(main())
