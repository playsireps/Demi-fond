import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8796"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; persist(); go('home')")
        ref=await pg.evaluate("JSON.stringify(UNI_REF)"); ref=json.loads(ref)
        seen={}
        for u,L in ref.items():
            print(f"== {u}")
            for v,sb,l,d in L:
                key=v+'/'+sb; seen.setdefault(key,[]).append(u)
                if v=='tCalc': continue
                await pg.evaluate(f"go('uni','{u}')"); await pg.wait_for_timeout(120)
                sel=f'.uni-ref .pm-btn[data-view="{v}"]'+(f'[data-sub="{sb}"]' if sb else '')
                el=await pg.query_selector(sel)
                if not el: print('  ✗ carte absente',key); continue
                await el.click(); await pg.wait_for_timeout(220)
                r=await pg.evaluate("({v:ui.view,s:ui.sub,t:document.querySelector('#tb-main').innerText,tabs:[...document.querySelectorAll('#main .tabs [role=tab], #main .tabs button')].map(b=>b.innerText.trim()+(b.getAttribute('aria-selected')==='true'?'*':'')),back:(document.querySelector('#main .btn-row .btn.small')||{}).innerText||'',nav:(document.querySelector('#profNav [aria-current]')||{}).innerText||''})")
                on=[t for t in r['tabs'] if t.endswith('*')]
                print(f"  {l[:34]:34s} → {r['v']}/{r['s']} | titre {r['t']} | onglet actif {on} | retour {r['back'][:24]} | barre {r['nav'].replace(chr(10),' ')}")
        d=[k for k,v in seen.items() if len(v)>1]; print('DOUBLONS dans les univers :',d)
        print('erreurs',errs); await b.close()
asyncio.run(main())
