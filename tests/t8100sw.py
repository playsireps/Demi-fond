import asyncio, json, shutil, os, subprocess
from playwright.async_api import async_playwright
SRV="/tmp/srv"; URL="http://localhost:8766/index.html"
def deploy(src):
    for f in os.listdir(SRV):
        p=os.path.join(SRV,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for f in ["index.html","sw.js","version.json","manifest.webmanifest"]:
        if os.path.exists(os.path.join(src,f)): shutil.copy(os.path.join(src,f),SRV)
    for d in ["img","icons","lib"]:
        s=os.path.join(src,d) if os.path.isdir(os.path.join(src,d)) else "/home/claude/demi-fond/"+d
        if os.path.isdir(s): shutil.copytree(s,os.path.join(SRV,d))
async def boot(p, ud):
    ctx=await p.chromium.launch_persistent_context(ud, executable_path="/usr/bin/google-chrome", args=["--no-sandbox"], viewport={"width":1024,"height":768})
    pg=ctx.pages[0] if ctx.pages else await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:150]))
    return ctx,pg,errs
async def sw_ready(pg):
    return await pg.evaluate("""(async()=>{ if(!navigator.serviceWorker) return 'pas de SW'; const r=await navigator.serviceWorker.ready; for(let i=0;i<60;i++){ const k=await caches.keys(); if(k.length){ const c=await caches.open(k.filter(x=>!/fonts/.test(x))[0]); const n=(await c.keys()).length; if(n>40) return {caches:k, entrees:n}; } await new Promise(r=>setTimeout(r,250)); } return {caches:await caches.keys()}; })()""")
async def main():
  async with async_playwright() as p:
    deploy("/tmp/pk860/demi-fond-pwa"); ud="/tmp/ud892"; shutil.rmtree(ud,ignore_errors=True)
    ctx,pg,errs=await boot(p,ud); await pg.goto(URL); await pg.wait_for_timeout(1500); r0=await sw_ready(pg)
    await pg.evaluate("closeModal(); S.pin='1234'; cls().name='Classe MAJ 801'; persist(); perso().carnet.push({id:'p1',d:todayKey(),tpl:'libre',min:20,src:'manuel'}); persoSave()")
    v0=await pg.evaluate("document.body.innerText.match(/Version [0-9.]+/)[0]")
    deploy("/tmp/pk8100/demi-fond-pwa")
    await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r&&r.update())"); await pg.wait_for_timeout(2500)
    await pg.reload(); await pg.wait_for_timeout(2000); await pg.reload(); await pg.wait_for_timeout(1500)
    r1=await pg.evaluate("(async()=>({caches:await caches.keys(), version:(document.body.innerText.match(/Version [0-9.]+/)||[''])[0], classe:cls().name, carnet:perso().carnet.length, img:(await (await fetch('img/accueil-heros.webp')).blob()).size, exm:(await (await fetch('img/ex-marche.webp')).blob()).size, neuve:(await (await fetch('img/w-echauffement.webp')).blob()).size, cacheNeuve:!!(await (await caches.open((await caches.keys()).find(k=>/v8100a/.test(k))||'x')).match('./img/w-echauffement.webp')), nWith:(document.documentElement.innerHTML.match(/function withCourse\\(/g)||[]).length}))()")
    await ctx.set_offline(True); await pg.reload(); await pg.wait_for_timeout(1500)
    off=await pg.evaluate("(document.body.innerText.match(/Version [0-9.]+/)||[''])[0]")
    print(json.dumps({'avant':v0,'apres':r1,'hors_connexion':off,'erreurs':errs},ensure_ascii=False)); await ctx.close()
asyncio.run(main())

