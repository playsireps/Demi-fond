import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream"]); errs=[]; R={}
        ctx=await b.new_context(viewport={"width":1024,"height":900},permissions=["camera"]); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; const pk=JSON.stringify(seancePacket('')); S.role='eleve'; applySeance(JSON.parse(pk)); S.cnSid=runners()[0].id; persist(); go('boite')"); await pg.wait_for_timeout(400)
        R['familles']=await pg.evaluate("[...document.querySelectorAll('.tb-cat h3 span')].map(x=>x.innerText)")
        R['outils']=await pg.evaluate("document.querySelectorAll('.tb-it').length")
        R['descriptions']=await pg.evaluate("[...document.querySelectorAll('.tb-it')].slice(0,5).map(x=>x.innerText.replace(/\\n/g,' — '))")
        await pg.screenshot(path="/tmp/t133_hub.png", full_page=True)
        # vitesse
        await pg.evaluate("go('tSpeed')"); await pg.wait_for_timeout(300)
        await pg.click("[data-action=spD][data-v='400']"); await pg.wait_for_timeout(200)
        await pg.click("[data-action=spGo]"); await pg.wait_for_timeout(200)
        await pg.evaluate("spState().t0=Date.now()-96000"); await pg.wait_for_timeout(300)
        await pg.click("[data-action=spStop]"); await pg.wait_for_timeout(300)
        R['vitesse 400 m en 1:36']=await pg.evaluate("[...document.querySelectorAll('.sp-res div')].map(x=>x.innerText.replace(/\\n/g,' '))")
        R['historique']=await pg.evaluate("document.querySelectorAll('.sw-laps tbody tr').length")
        await pg.screenshot(path="/tmp/t133_sp.png", full_page=True)
        # FC
        await pg.evaluate("go('tFc')"); await pg.wait_for_timeout(300)
        R['algorithme 72 bpm (signal simulé)']=await pg.evaluate("(()=>{const smp=[];let t=Date.now();for(let i=0;i<600;i++){t+=33+(i%3);const s=Math.sin(2*Math.PI*1.2*(i*0.0337))*2+Math.sin(i*0.7)*0.4+i*0.01;smp.push([t,150+s]);}const r=fcBpmFrom(smp);return r?[r.bpm,Math.round(r.q*100)/100]:null})()")
        R['algorithme 110 bpm']=await pg.evaluate("(()=>{const smp=[];let t=Date.now();for(let i=0;i<600;i++){t+=33;const s=Math.sin(2*Math.PI*(110/60)*(i*0.033))*2;smp.push([t,150+s+Math.random()*0.6]);}const r=fcBpmFrom(smp);return r?r.bpm:null})()")
        R['bruit seul']=await pg.evaluate("(()=>{const smp=[];let t=Date.now();for(let i=0;i<600;i++){t+=33;smp.push([t,150+Math.random()*2]);}const r=fcBpmFrom(smp);return r?[r.bpm,Math.round(r.q*100)/100]:null})()")
        await pg.fill("[data-fc=beats]","36"); await pg.dispatch_event("[data-fc=beats]","change"); await pg.wait_for_timeout(300)
        R['comptage 36 en 30 s']=await pg.evaluate("[...document.querySelectorAll('.fc-m .chip.good')].map(x=>x.innerText)")
        await pg.click(".fc-m [data-action=fcUse]"); await pg.wait_for_timeout(300)
        for i in range(8):
            await pg.evaluate("(()=>{const T=ui.fcTap=ui.fcTap||[];T.push((T.length?T[T.length-1]:Date.now())+800)})()")
        await pg.evaluate("render()"); await pg.wait_for_timeout(200)
        R['tapotement 800 ms']=await pg.evaluate("fcTapBpm()")
        await pg.fill("[data-fc=age]","14"); await pg.dispatch_event("[data-fc=age]","change"); await pg.wait_for_timeout(300)
        R['FC max (14 ans)']=await pg.evaluate("document.querySelector('[data-fc=max]').value || document.querySelector('[data-fc=max]').placeholder")
        R['tableau FCE']=await pg.evaluate("[...document.querySelectorAll('.fc-t tbody tr')].map(x=>x.innerText.replace(/\\t/g,' | '))")
        await pg.click("[data-action=fcPct][data-v='90']"); await pg.wait_for_timeout(200)
        R['avec 90 %']=await pg.evaluate("document.querySelectorAll('.fc-t tbody tr').length")
        await pg.click("[data-action=fcSave]"); await pg.wait_for_timeout(200)
        R['enregistré dans le carnet']=await pg.evaluate("[cnData()[S.cnSid].fcr, cnData()[S.cnSid].fcm]")
        await pg.click("[data-action=fcCamGo]"); await pg.wait_for_timeout(2500)
        R['caméra en cours (appareil simulé)']=await pg.evaluate("[!!fcCam, (document.getElementById('fcCamMsg')||{}).innerText]")
        await pg.wait_for_timeout(24000)
        R['caméra : fin']=await pg.evaluate("[!!fcCam, JSON.stringify(ui.fcCam)]")
        await pg.screenshot(path="/tmp/t133_fc.png", full_page=True)
        # iOS 12 sans getUserMedia
        await pg.evaluate("navigator.mediaDevices.getUserMedia=undefined; ui.fcCam=null; render()")
        await pg.click("[data-action=fcCamGo]"); await pg.wait_for_timeout(300)
        R['sans caméra']=await pg.evaluate("(document.querySelector('.fc-m .warn')||{}).innerText")
        # enseignant : réglage par sous-outil
        await pg.evaluate("S.role='prof'; ui.unlocked=true; S.settings.tbOff=['base','vma','pass','piste','min']; go('boite')"); await pg.wait_for_timeout(300)
        R['enseignant : tous les outils visibles']=await pg.evaluate("document.querySelectorAll('.tb-it').length")
        R['tbCfg : puces']=await pg.evaluate("(d=>{d.innerHTML=tbCfgHtml();return d.querySelectorAll('.pg-chip').length+' puces, '+d.querySelectorAll('.pg-chip.on').length+' actives'})(document.createElement('div'))")
        await pg.evaluate("S.role='eleve'; go('boite')"); await pg.wait_for_timeout(300)
        R['élève : calculateurs masqués, minuteur → intervalles']=await pg.evaluate("[[...document.querySelectorAll('.tb-it b')].map(x=>x.innerText).filter(t=>/calculateurs|Minuteur/i.test(t)), (document.querySelector('.tb-it [data-action=tTimeOpen]')||document.querySelector('[data-action=tTimeOpen]')||{dataset:{}}).dataset.k]")
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
