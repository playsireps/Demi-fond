import asyncio,json
from playwright.async_api import async_playwright
SCAN="""(()=>{const out=new Set();const w=document.createTreeWalker(document.querySelector('#main'),NodeFilter.SHOW_TEXT,null);let n;while(n=w.nextNode()){const t=n.nodeValue.trim(); const pe=n.parentElement; if(pe&&pe.closest('select'))continue; if(t && /[a-zà-ÿ]{3}/i.test(t) && /\\b(le|la|les|de|du|des|à|ma|mon|mes|je|tu|ton|ta|tes|une|un|et|pour|avec|série|course|choisis|calcul|vitesse|durée|récupération|battements|départ|arrivée|bilan|réglages|coureurs|carnet|exercice|ajouter|copier|retirer|fréquence)\\b/i.test(t)) out.add(t.slice(0,200));} document.querySelectorAll('#main [placeholder]').forEach(i=>{const t=i.getAttribute('placeholder'); if(/[a-zà-ÿ]{4}/i.test(t)) out.add('PH:'+t)}); return [...out]})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366})
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("""closeModal(); S.role='prof'; ui.unlocked=true; const q=cyclePlan()[0]; q.date=todayKey(); if(!W_().list.length){W_().list.push(Object.assign({},WU_SUGG[0],{id:"w1"}));} q.items=["warm:"+W_().list[0].id,"course:"+S.settings.courses[0].id]; CN().imp={wu:false,crs:false,test:false,jeu:false,bil:false}; persist()""")
        pk=await pg.evaluate("JSON.stringify(seancePacket(''))")
        await pg.evaluate(f"S.role='eleve'; applySeance({pk}); S.lang='en'; S.cnSid=runners()[0].id; persist()")
        allm=set()
        async def scan(js):
            await pg.evaluate(js); await pg.wait_for_timeout(500)
            for x in await pg.evaluate(SCAN): allm.add(x)
        await scan("go('boite')")
        await scan("spState().d='400'; spState().t0=Date.now()-96000; spState().t=96; spState().h=[{d:400,t:96,vma:12}]; go('tSpeed')")
        await scan("fcState().beats='36'; fcState().age='14'; ui.fcTap=[0,800,1600,2400,3200,4000,4800]; ui.fcCam={on:false,res:72}; go('tFc')")
        await scan("ui.fcCam={on:false,err:'Signal trop faible : je n\\'ai pas pu compter tes battements. Couvre bien l\\'objectif, reste immobile, ou mesure ton pouls avec le comptage.'}; ui.fcCnt={t0:Date.now(),done:false}; render()")
        await scan("const D=cnStu(S.cnSid), P=plOf(D); P.wu.s=[['Marche active','Grands pas',120]]; P.c=[{n:'',ty:'dur',p:[{dur:'3:00',pct:'85',rest:'1:00',re:'600'}]},{n:'',ty:'dist',p:[{dist:'500',pct:'90',rest:'1:00',re:'2:20'}]}]; P.t={id:'cooper',res:'1250'}; P.j={id:'loups'}; P.b=['ana','aime','appris']; go('carnet')")
        await scan("go('reglEl')")
        await scan("go('home')")
        json.dump(sorted(allm),open('/tmp/fr138.json','w'),ensure_ascii=False,indent=0); print(len(allm))
        await b.close()
asyncio.run(main())
