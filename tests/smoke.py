import asyncio, json, sys
from playwright.async_api import async_playwright
URL="http://localhost:8765/index.html"
TEACH=[("menu",None)]+[("prep",x) for x in ['eleves','piste','courses','points','sons','cycle','prog']]+[("piliers",x) for x in ['position','auto','compare','suivi','saisie']]+[("vma",x) for x in ['cooper','vameval','leger','gacon']]+[("projet",x) for x in ['contrats','eleve','calcul','table']]+[("exos",x) for x in ['frac','loups','aventuriers','kart']]+[("course",None),("echange","qr"),("echange","recup")]+[("bilans",x) for x in ['synthese','seance','historique','export']]+[("carnetcfg",None),("cartesProf",None),("evaluation",None)]
AUDIT="""(()=>{const m=document.querySelector('#main'); const vis=e=>{const r=e.getBoundingClientRect(); return r.width>0&&r.height>0};
 const imgs=Array.from(m.querySelectorAll('img')).filter(vis); const noalt=imgs.filter(i=>!i.hasAttribute('alt')).length; const broken=imgs.filter(i=>i.complete&&i.naturalWidth===0).length;
 const btn=Array.from(m.querySelectorAll('button')).filter(vis).filter(b=>!(b.textContent.trim()||b.getAttribute('aria-label')||b.title)).length;
 const inp=Array.from(m.querySelectorAll('input:not([type=hidden]):not([type=file]),select,textarea')).filter(vis).filter(i=>!(i.closest('label')||i.getAttribute('aria-label')||i.title||(i.id&&document.querySelector('label[for=\"'+i.id+'\"]'))||i.placeholder)).length;
 const ids={}; document.querySelectorAll('[id]').forEach(e=>{ids[e.id]=(ids[e.id]||0)+1}); const dup=Object.keys(ids).filter(k=>ids[k]>1);
 const tiny=Array.from(m.querySelectorAll('*')).filter(e=>e.children.length===0&&e.textContent.trim()&&vis(e)&&parseFloat(getComputedStyle(e).fontSize)<11).length;
 return {len:m.innerText.length, over:document.documentElement.scrollWidth>innerWidth+1, noalt, broken, btn, inp, dup:dup.slice(0,3), tiny};})()"""
async def run(p, w, h, tag):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=await b.new_context(viewport={"width":w,"height":h}); pg=await ctx.new_page(); errs=[]; cons=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:120])); pg.on("console",lambda m: cons.append(m.text[:120]) if m.type=="error" else None)
    await pg.goto(URL); await pg.wait_for_timeout(1500)
    await pg.evaluate("closeModal(); S.pin='1234'; S.role='prof'; ui.unlocked=true; cls().students.forEach((s,i)=>{s.vma=11+i%5}); persist()")
    res={}; prob=[]
    for v,sub in TEACH:
        n0=len(errs)
        await pg.evaluate(f"go('{v}'{(',' + json.dumps(sub)) if sub else ''})"); await pg.wait_for_timeout(250)
        a=await pg.evaluate(AUDIT); key=f"P:{v}/{sub or ''}"; res[key]=a
        if len(errs)>n0 or a['over'] or a['broken'] or a['len']<40: prob.append((key,a,errs[n0:]))
    pk=await pg.evaluate("JSON.stringify(seancePacket(''))")
    await pg.evaluate(f"S.role='eleve'; applySeance({pk}); S.tabletSel=cls().students.slice(0,3).map(s=>s.id); ui.pjMe=runners()[0].id; ui.epsObs=runners()[0].id; ui.bdId='vma'; ui.pExId='chev'; ui.pFicheId='hydra'; ui.pFamId='relais'; ui.pPlan=pBuild({{tpl:'metronome',T:20}}); ui.pRun=null; ui.qz={{id:'vma',i:0,ans:[],ord:[[0,1,2],[0,1,2],[0,1,2]]}}")
    EL=await pg.evaluate("ELEVE_VIEWS.slice()")
    for v in EL:
        if v in ("receive","cardScan"): continue   # caméra
        n0=len(errs)
        await pg.evaluate(f"go('{v}')"); await pg.wait_for_timeout(200)
        a=await pg.evaluate(AUDIT); key=f"E:{v}"; res[key]=a
        if len(errs)>n0 or a['over'] or a['broken'] or a['len']<40: prob.append((key,a,errs[n0:]))
    # mode Terrain sur quelques écrans
    await pg.evaluate("S.hc=true; applyHc && applyHc()") if await pg.evaluate("typeof applyHc==='function'") else await pg.evaluate("S.hc=true; document.body.classList.add('hc')")
    for v in ["home","eps","epsCoureur","perso","pRun","boite","tBd"]:
        n0=len(errs); await pg.evaluate(f"go('{v}')"); await pg.wait_for_timeout(150); a=await pg.evaluate(AUDIT)
        if len(errs)>n0 or a['over']: prob.append(("HC:"+v,a,errs[n0:]))
    tot={k:sum((x[k] if isinstance(x[k],int) else len(x[k])) for x in res.values()) for k in ['noalt','btn','inp','tiny','dup']}
    print(f"{tag} {w}x{h} : {len(res)} écrans + 7 en mode Terrain · problèmes : {len(prob)} · erreurs JS : {len(errs)} · console : {len(set(cons))} · a11y cumulés {tot}")
    for x in prob[:12]: print('   ',x[0],{k:x[1][k] for k in ['len','over','broken']},x[2][:1])
    if tag=="desktop": json.dump(res,open('/tmp/smoke_res.json','w'))
    print('   console:',list(set(cons))[:4])
    await b.close()
async def main():
    async with async_playwright() as p:
        for w,h,tag in [(390,844,"phone"),(768,1024,"portrait"),(1024,768,"paysage"),(1440,900,"desktop")]:
            await run(p,w,h,tag)
asyncio.run(main())
