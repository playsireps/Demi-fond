import asyncio, json, sys
from playwright.async_api import async_playwright
PORT=sys.argv[1]
COLLECT=open('/home/claude/ux/crawlEl.py').read().split('COLLECT="""')[1].split('"""')[0]
VIEWS=["home","eps","perso","boite","epsAvant","epsPendant","epsCoureur","epsObs","epsApres","epsParcours","carnet","send","receive","observer","evalgrid","projetEl","bilans","course","reglEl","pPrep","pLib","pSeance","pEchauf","pRun","pRecup","pCarnet","pBuilder","pEx","pFiche","pFam","pFamA","pSecu","tCalc","tTime","tSw","tRpe","tLex","tBdList","tBd","tQuiz","tQuizList","tCards","tKnow","pPass","diag"]
DEEP=["pOpen","bdOpen","qzStart","pOpenEx","pOpenFam","pOpenFiche","cdOpen","tCalc","pcTab","pp","pFamT","epsQ","readLearn","bdRead","pSet","pbAdd","ttSet","tTimeOpen","pRunOpen","pStart"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        setup=f"S.role='eleve'; applySeance({pkt}); ui.pjMe=runners()[0].id; ui.evMe=runners()[0].id; ui.obsBy=runners()[0].id; S.cnSid=runners()[0].id; persist(); S.lang='en'; render();"
        await pg.evaluate(setup)
        allS=set()
        async def col():
            for t in await pg.evaluate(COLLECT): allS.add(t)
        for v in VIEWS:
            n=await pg.evaluate(f"closeModal(); go('{v}'); [...document.querySelectorAll('[data-action]')].filter(e=>{json.dumps(DEEP)}.includes(e.dataset.action)).length")
            for i in range(min(n,40)):
                try:
                    await pg.evaluate(f"closeModal(); go('{v}')"); await pg.wait_for_timeout(60)
                    ok=await pg.evaluate(f"(()=>{{const L=[...document.querySelectorAll('[data-action]')].filter(e=>{json.dumps(DEEP)}.includes(e.dataset.action)); const e=L[{i}]; if(!e)return false; e.click(); return true}})()")
                    if not ok: continue
                    await pg.wait_for_timeout(120); await col()
                    # parcours de quiz / BD : avancer en cliquant la 1re réponse ou « suivant »
                    for k in range(14):
                        nx=await pg.evaluate("(()=>{const e=document.querySelector('#modalRoot [data-action^=\"qz\"], #main [data-action^=\"qz\"]:not([data-action=\"qzStart\"]), #main [data-action=\"bdNext\"], #modalRoot [data-action=\"bdNext\"], #main [data-action=\"pNext\"]'); if(!e)return false; e.click(); return true})()")
                        if not nx: break
                        await pg.wait_for_timeout(80); await col()
                except Exception as e: errs.append(v+str(i)+':'+str(e)[:60])
        await pg.evaluate("closeModal()")
        json.dump(sorted(allS),open('/tmp/en_seen.json','w'),ensure_ascii=False,indent=0)
        tot=sum(len(x) for x in allS)
        print('chaînes',len(allS),'caractères',tot,'mots ~',sum(len(x.split()) for x in allS)); print('erreurs',errs[:6]); await b.close()
asyncio.run(main())
