import asyncio, sys, json
from playwright.async_api import async_playwright
PORT=sys.argv[1]
JS = r"""(()=>{
 const out={};
 const c1=S.settings.courses[0];
 // Course 2 fictive : 3 périodes de 4 min, distincte de c1
 const c2={id:"testC2",name:"Test R01",periods:[{dur:240,pct:80},{dur:240,pct:85},{dur:240,pct:90}],rest:60};
 S.settings.courses.push(c2);
 const before=S.currentCourseId;
 out.c1=c1.id; out.c1periods=c1.periods.length;
 out.byId = withCourse(c2.id, ()=>course().id);
 out.byObj = withCourse(c2, ()=>course().id);
 out.periodsById = withCourse(c2.id, ()=>P().length);
 out.restored = S.currentCourseId===before;
 S.settings.courses.pop();
 out.nDecl = (String(document.documentElement.innerHTML).match(/function withCourse\(/g)||[]).length;
 return out;})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        r=await pg.evaluate(JS); r["pageErrors"]=errs
        print(json.dumps(r,ensure_ascii=False)); await b.close()
asyncio.run(main())
