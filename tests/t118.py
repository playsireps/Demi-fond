import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1300}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; S.settings.scoring.contratMode='choisi'; S.currentCourseId=S.settings.courses[0].id; go('projet','contrats')"); await pg.wait_for_timeout(300)
        print('ordre', await pg.evaluate("[...document.querySelectorAll('#main h2, #main h3')].map(h=>h.innerText.slice(0,40)).filter(t=>/Attendus|Suivi|Projet/.test(t))"))
        print('suivi dans attendus', await pg.evaluate("!!document.querySelector('#ctAtt #ctPil')"))
        s=await pg.evaluate("const s=runners()[0]; [s.id, s.vma, P().map(p=>p.dur)]"); sid=s[0]
        print('élève', s)
        sel=f'[data-pjp="0"][data-u="pl"][data-sid="{sid}"]'
        print('avant', await pg.evaluate(f"[document.querySelector('{sel}').value, document.querySelector('[data-pjp=\"0\"][data-u=pct][data-sid=\"{sid}\"]').value]"))
        await pg.fill(sel,'14'); await pg.dispatch_event(sel,'change'); await pg.wait_for_timeout(200)
        print('plots 14 →', await pg.evaluate(f"[document.querySelector('{sel}').value, document.querySelector('[data-pjp=\"0\"][data-u=pct][data-sid=\"{sid}\"]').value, ctProj(runners()[0],0)]"))
        sp=f'[data-pjp="1"][data-u="pct"][data-sid="{sid}"]'
        await pg.fill(sp,'90'); await pg.dispatch_event(sp,'change'); await pg.wait_for_timeout(200)
        print('% 90 →', await pg.evaluate(f"[document.querySelector('[data-pjp=\"1\"][data-u=pl][data-sid=\"{sid}\"]').value, document.querySelector('{sp}').value, ctProj(runners()[0],1)]"))
        await pg.fill(sel,''); await pg.dispatch_event(sel,'change'); await pg.wait_for_timeout(200)
        print('vidé → auto', await pg.evaluate(f"[ctProj(runners()[0],0), document.querySelector('{sel}').value, document.querySelector('{sel}').closest('.pj-r').innerText.includes('auto')]"))
        # distance
        await pg.evaluate("S.currentCourseId=S.settings.courses.find(c=>c.type==='dist').id; render()"); await pg.wait_for_timeout(250)
        st=f'[data-pjp="0"][data-u="t"][data-sid="{sid}"]'
        print('distance avant', await pg.evaluate(f"[document.querySelector('{st}').value, document.querySelector('[data-pjp=\"0\"][data-u=pct][data-sid=\"{sid}\"]').value]"))
        await pg.fill(st,'3:20'); await pg.dispatch_event(st,'change'); await pg.wait_for_timeout(200)
        print('temps 3:20 →', await pg.evaluate(f"[document.querySelector('{st}').value, document.querySelector('[data-pjp=\"0\"][data-u=pct][data-sid=\"{sid}\"]').value]"))
        await pg.screenshot(path="/tmp/pj118.png", full_page=False)
        print(errs); await b.close()
asyncio.run(main())
