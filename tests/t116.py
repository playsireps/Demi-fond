import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e))); R={}
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        # 1 menus
        for u in ["eleves","prepare","anime","evalue","bilan","params","partage"]:
            await pg.evaluate(f"go('uni','{u}')"); await pg.wait_for_timeout(80)
            R['1 '+u]=await pg.evaluate("[...document.querySelectorAll('.uni-ref .pm-btn')].map(b=>b.childNodes[0].textContent.trim())")
        R['1b univers accueil']=await pg.evaluate("go('home'); [...document.querySelectorAll('.uni-card h3')].map(h=>h.innerText)")
        # onglets actifs
        for v,s_ in [("prep","obs"),("prep","cycle"),("piliers","position"),("piliers","saisie"),("cartesProf",None),("bilans","historique"),("bilans","synthese")]:
            await pg.evaluate(f"go({json.dumps(v)},{json.dumps(s_)})"); await pg.wait_for_timeout(100)
            R['1c '+v+'/'+str(s_)]=await pg.evaluate("[(document.querySelector('.sect-head h2')||{}).innerText, [...document.querySelectorAll('.tabs .tab.on')].map(t=>t.innerText)]")
        # 2 contrats
        await pg.evaluate("S.settings.scoring.contratMode='choisi'; go('projet','contrats')"); await pg.wait_for_timeout(200)
        R['2 titres']=await pg.evaluate("[...document.querySelectorAll('#main h2')].map(h=>h.innerText.slice(0,45))")
        R['2b mot pilotage visible']=await pg.evaluate("go('home'); /[Pp]ilotage/.test(document.querySelector('#main').innerText)")
        # 3 carnet
        await pg.evaluate("go('carnetcfg','carnet')"); await pg.wait_for_timeout(150)
        R['3 carnet']=await pg.evaluate("[...document.querySelectorAll('#main h2')].map(h=>h.innerText.split('\\n')[0]).filter(t=>/reçus/.test(t))")
        # 4 séquence
        await pg.evaluate("const P=cyclePlan(); P[0].date='2026-11-20'; P[1].date='2026-11-27'; P[2].date=todayKey(); persist(); go('prep','prog')"); await pg.wait_for_timeout(200)
        R['4 ordre']=await pg.evaluate("[...document.querySelectorAll('#main > section.prog-card .prog-n')].map(e=>e.innerText).slice(0,3)")
        R['4b passées en bas']=await pg.evaluate("[!!document.querySelector('details.pg-past'), [...document.querySelectorAll('details.pg-past .prog-n')].map(e=>e.innerText)]")
        await pg.fill('#cyNb2','6'); await pg.dispatch_event('#cyNb2','change'); await pg.wait_for_timeout(200)
        R['4c nombre de séances']=await pg.evaluate("[CY().nbSeances, cyclePlan().length, document.querySelectorAll('.prog-card').length]")
        await pg.evaluate("go('prep','cycle')"); await pg.wait_for_timeout(100)
        R['4d piliers & maîtrise sans nb']=await pg.evaluate("[!document.querySelector('#cyNb'), !document.querySelector('[data-action=cyWhen]'), document.querySelector('#main h2').innerText]")
        # 5 positionner
        await pg.evaluate("CY().posPil=undefined; const pl=cyclePlan()[2]; pl.pil=[CY().piliers[0].id]; persist(); ui.pilDate=todayKey(); go('piliers','position')"); await pg.wait_for_timeout(150)
        R['5 défaut']=await pg.evaluate("[[...document.querySelectorAll('.pos-cfg [aria-pressed=true]')].map(b=>b.innerText), document.querySelectorAll('.pil-tabs [data-action=pilSel]').length]")
        await pg.click('[data-action=posPil][data-v=tous]'); await pg.wait_for_timeout(100)
        R['5b tous']=await pg.evaluate("document.querySelectorAll('.pil-tabs [data-action=pilSel]').length")
        await pg.click('.pos-cfg [data-action=cyWhen][data-v=course]'); await pg.wait_for_timeout(100)
        R['5c chaque course']=await pg.evaluate("[CY().when, document.querySelectorAll('[data-action=pilCtx]').length]")
        await pg.evaluate("CY().when='seance'; CY().posPil='lecon'; persist()")
        # 6 observation
        await pg.evaluate("S.settings.evEl={mode:'auto',when:'seance'}; go('prep','obs')"); await pg.wait_for_timeout(150)
        R['6 auto seule : plan masqué']=await pg.evaluate("[!document.querySelector('[data-action=opMode]'), [...document.querySelectorAll('[data-action=evCfg][data-k=mode]')].map(b=>b.innerText)]")
        await pg.click('[data-action=evCfg][data-k=mode][data-v=co]'); await pg.wait_for_timeout(100)
        R['6b observation : plan affiché']=await pg.evaluate("!!document.querySelector('[data-action=opMode]')")
        R['6c terme co-observation']=await pg.evaluate("/co-observation/i.test(document.body.innerText)")
        # 7 cartes
        await pg.evaluate("go('cartesProf')"); await pg.wait_for_timeout(150)
        await pg.click('details summary[data-action=cdCfgT]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action=cdTog][data-id=premier]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action=cdXAdd]'); await pg.wait_for_timeout(100)
        await pg.fill('[data-cdx="0"][data-k=t]','Coach bienveillant'); await pg.dispatch_event('[data-cdx="0"][data-k=t]','change')
        await pg.fill('[data-cdx="0"][data-k=learn]','Je sais conseiller un camarade'); await pg.dispatch_event('[data-cdx="0"][data-k=learn]','change'); await pg.wait_for_timeout(100)
        await pg.evaluate("render()"); await pg.wait_for_timeout(100)
        R['7 cartes proposées']=await pg.evaluate("[profCards().length, PCARDS.length, profCards().some(c=>c.id==='premier'), [...document.querySelectorAll('[data-cpc]')].length]")
        kid=await pg.evaluate("CDS().custom[0].id")
        pkC=await pg.evaluate(f"JSON.stringify({{k:'C', c:['{kid}','allure'], x:[{{id:'{kid}', t:'Coach bienveillant', l:'Je sais conseiller un camarade'}}], n:'Léo A.', d:todayKey()}})")
        # 8 boîte à outils + langue
        await pg.evaluate("go('params','eleves')"); await pg.wait_for_timeout(150)
        await pg.click('[data-action=tbTog][data-k=tLex]'); await pg.wait_for_timeout(100)
        await pg.click('[data-action=elvLang][data-v=en]'); await pg.wait_for_timeout(100)
        R['8 réglages']=await pg.evaluate("[S.settings.tbOff, ELV().langMode, ELV().lang]")
        await pg.evaluate("go('prep','vmatab')"); await pg.wait_for_timeout(100)
        R['9 table VMA ouverte']=await pg.evaluate("[!document.querySelector('details#pctTable'), document.querySelectorAll('#pctTable [data-pt]').length>0]")
        await pg.evaluate("const pl=cyclePlan()[2]; pl.ok=true; persist()")
        pk=await pg.evaluate("JSON.stringify(seancePacket())")
        pg2=await b.new_page(viewport={"width":390,"height":844}); pg2.on("pageerror",lambda e:errs.append('élève:'+str(e)))
        await pg2.add_init_script("window.__said=[]; const _S=window.speechSynthesis; if(_S){ _S.speak=function(u){window.__said.push(u.text+'|'+u.lang)}; }")
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1200)
        await pg2.evaluate("localStorage.clear(); location.reload()"); await pg2.wait_for_timeout(1500)
        await pg2.evaluate(f"closeModal(); S.role='eleve'; applySeance({pk}); persist(); render()"); await pg2.wait_for_timeout(200)
        R['10 élève : langue imposée']=await pg2.evaluate("[S.lang, document.documentElement.lang]")
        await pg2.evaluate("go('reglEl')"); await pg2.wait_for_timeout(150)
        R['10b réglages sans choix de langue']=await pg2.evaluate("[!document.querySelector('[data-action=langSet]'), /teacher/i.test(document.querySelector('#main').innerText)]")
        await pg2.evaluate("go('boite')"); await pg2.wait_for_timeout(150)
        R['11 boîte élève sans lexique']=await pg2.evaluate("[!document.querySelector('.tb-it[data-view=tLex]'), document.querySelectorAll('.tb-it').length]")
        # écoute sur téléphone
        R['12 bouton écoute visible (téléphone)']=await pg2.evaluate("(b=>b? [b.getBoundingClientRect().width>0, getComputedStyle(b).display]:null)(document.querySelector('[data-action=listen]'))")
        await pg2.evaluate("S.lang='fr'; go('eps')"); await pg2.wait_for_timeout(200)
        await pg2.click('[data-action=listen]'); await pg2.wait_for_timeout(200)
        R['12b lecture en phrases courtes']=await pg2.evaluate("[window.__said.length, Math.max(...window.__said.map(x=>x.length)), window.__said[0]]")
        # cartes élève
        await pg2.evaluate(f"(()=>{{const p={pkC}; const P_=pKnow(); P_.xcards=P_.xcards||[]; p.x.forEach(x=>P_.xcards.push({{id:x.id,t:x.t,learn:x.l}})); p.c.forEach(id=>{{P_.cards[id]=P_.cards[id]||{{}}; P_.cards[id].prof={{d:p.d,n:p.n}};}}); persoSave(); go('tCards');}})()"); await pg2.wait_for_timeout(200)
        R['13 carte ajoutée chez l élève']=await pg2.evaluate("[...document.querySelectorAll('.cd .cd-t')].map(e=>e.innerText).filter(t=>/Coach/.test(t))")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
