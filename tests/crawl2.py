import asyncio, json, sys
from playwright.async_api import async_playwright
SCREENS = [("menu",None),("home",None),("params",None)]+[("uni",u) for u in ["eleves","prepare","contrats","anime","evalue","partage","ressources"]]
SECT = {"prep":["eleves","piste","courses","points","sons","cycle","prog"],
 "piliers":["position","auto","compare","suivi","saisie"],
 "evaluation":["grille","fiches"],
 "vma":["cooper","vameval","leger","gacon"],
 "projet":["contrats","eleve","calcul","table"],
 "exos":["frac","loups","aventuriers","kart"],
 "course":[None],"echange":["qr","recup"],
 "bilans":["synthese","seance","historique","export"],
 "carnetcfg":[None],"cartesProf":[None]}
for v,subs in SECT.items():
    for s in subs: SCREENS.append((v,s))
COLLECT = r"""(()=>{
 const vis=e=>{const r=e.getBoundingClientRect(); return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
 const zone=e=>e.closest('#dock')?'dock':e.closest('#topbar')?'topbar':e.closest('.modal,#modal,[role=dialog]')?'modal':'main';
 const btns=[...document.querySelectorAll('button,[data-action],a[href^="#"]')].filter(vis).map(b=>({z:zone(b),a:b.dataset.action||'',v:b.dataset.view||'',s:b.dataset.sub||b.dataset.t||'',t:(b.innerText||b.getAttribute('aria-label')||b.title||'').replace(/\s+/g,' ').trim().slice(0,70)}));
 const inputs=[...document.querySelectorAll('input,textarea')].filter(vis).filter(e=>e.type!=='hidden').map(i=>({z:zone(i),ty:i.tagName==='TEXTAREA'?'textarea':i.type,f:i.dataset.f||i.name||i.id||'',l:(i.closest('label')?i.closest('label').innerText:'').replace(/\s+/g,' ').trim().slice(0,50)}));
 const selects=[...document.querySelectorAll('select')].filter(vis).map(s=>({z:zone(s),f:s.dataset.f||s.name||s.id||'',n:s.options.length}));
 const h=[...document.querySelectorAll('#main h2,#main h3')].filter(vis).map(x=>x.innerText.replace(/\s+/g,' ').trim().slice(0,60)).slice(0,12);
 return {title:(document.querySelector('#topbar h1,#topbar .ttl')||{}).innerText||document.title, btns, inputs, selects, h};})()"""
async def main():
    port=sys.argv[1]; out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{port}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal&&closeModal(); S.role='prof'; ui.unlocked=true; persist&&persist();")
        for v,s in SCREENS:
            tabs=["avant","pendant","apres"] if (v=="home" and "--ck" in sys.argv) else [None]
            for t in tabs:
                if t: await pg.evaluate(f"ui.ckTab='{t}'")
                await pg.evaluate(f"closeModal&&closeModal(); go({json.dumps(v)},{json.dumps(s)})"); await pg.wait_for_timeout(350)
                r=await pg.evaluate(COLLECT); r["view"]=v; r["sub"]=s
                r["actual"]=await pg.evaluate("[ui.view,ui.sub]")
                out[(f"{v}/{s}" if s else v)+(f"#{t}" if t else "")]=r
        out["_errors"]=errs
        await b.close()
    json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False,indent=1)
    print(len(SCREENS),"écrans, erreurs:",len(errs))
asyncio.run(main())
