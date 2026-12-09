import asyncio, json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport={"width":1024,"height":768}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:150]))
    await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1500); R={}
    await pg.evaluate("closeModal(); S.pin='1234'; S.role='prof'; ui.unlocked=true; cls().students.forEach((s,i)=>{s.vma=11+i%5}); persist()")
    G=[]
    for tab,acts in [('frac',['zrMission','zrChaser','frForme','frCell']),('loups',['gMode','zrChaser','zrMission']),('aventuriers',['railBuy','railRun','railT']),('kart',['kTab','gMode'])]:
        await pg.evaluate(f"go('exos','{tab}')"); await pg.wait_for_timeout(300)
        done=[]
        for a in acts:
            n0=len(errs); before=await pg.evaluate("document.querySelector('#main').innerHTML.length+'|'+JSON.stringify(S).length")
            ok=await pg.evaluate(f"""(()=>{{const L=Array.from(document.querySelectorAll('#main [data-action="{a}"]')).filter(x=>!x.disabled&&x.offsetParent); if(!L.length) return false; L[Math.min(1,L.length-1)].click(); return true;}})()""")
            await pg.wait_for_timeout(250)
            if ok:
                after=await pg.evaluate("document.querySelector('#main').innerHTML.length+'|'+JSON.stringify(S).length")
                done.append(f"{a}:{'modifié' if after!=before else 'inchangé'}{'' if len(errs)==n0 else ':ERREUR'}")
        G.append([tab,done])
    R['jeux (commandes cliquées)']=G
    # évaluation côté élève : grille de l'enseignant
    await pg.evaluate("EVC().mode='both'; persist()"); pk=await pg.evaluate("JSON.stringify(seancePacket(''))")
    await pg.evaluate(f"S.role='eleve'; applySeance({pk}); S.tabletSel=cls().students.slice(0,3).map(s=>s.id); go('evalgrid')"); await pg.wait_for_timeout(300)
    steps=[]
    k0=await pg.evaluate("JSON.stringify(cls()).length")
    for a in ['evMe','evMode','evRun','evSetA','evSetC','evDeg']:
        ok=await pg.evaluate(f"""(()=>{{const b=Array.from(document.querySelectorAll('[data-action="{a}"]')).find(x=>!x.disabled&&x.offsetParent); if(!b) return false; b.click(); return true;}})()"""); await pg.wait_for_timeout(200)
        if ok: steps.append(a)
    k1=await pg.evaluate("JSON.stringify(cls()).length")
    R['évaluation élève : commandes utilisées']=steps; R['évaluation : données de classe modifiées']=k1!=k0
    R['évaluation : transmise dans le QR résultats']=await pg.evaluate("(()=>{const p=resultsPacket().pkt||resultsPacket(); const t=JSON.stringify(p); return ['ae','ce','ev','au'].filter(k=>t.indexOf('\"'+k+'\"')>=0)})()")
    for k,v in R.items(): print(k,'→',v)
    print('errs',errs); await b.close()
asyncio.run(main())
