import asyncio, sys, json
from playwright.async_api import async_playwright
JS = r"""(()=>{
 const s=runners().find(x=>x.vma)||runners()[0]; if(!s.vma) s.vma=12;
 const c2={id:"testC2",name:"Test R01",periods:[{dur:360,pct:70}],rest:0};
 S.settings.courses.push(c2);
 const prev=S.currentCourseId;
 const viaWith = withCourse(c2.id, ()=>targetPlots(s,0));
 S.currentCourseId=c2.id; const direct=targetPlots(s,0); S.currentCourseId=prev;
 const c1=S.settings.courses[0]; S.currentCourseId=c1.id; const c1v=targetPlots(s,0); S.currentCourseId=prev;
 S.settings.courses.pop();
 return {vma:s.vma, c2_direct:direct, c2_via_withCourse:viaWith, c1:c1v, ok: viaWith===direct};})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page()
        await pg.goto(f"http://localhost:{sys.argv[1]}/index.html"); await pg.wait_for_timeout(1500)
        print(json.dumps(await pg.evaluate(JS))); await b.close()
asyncio.run(main())
