import asyncio,json,base64,io,sys
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
PORT=sys.argv[1] if len(sys.argv)>1 else "8797"
IOS12="""delete window.createImageBitmap; delete window.BarcodeDetector; delete window.DecompressionStream; delete window.CompressionStream;
try{ Object.defineProperty(File.prototype,'text',{value:undefined}); Object.defineProperty(Blob.prototype,'text',{value:undefined}); }catch(e){}
Object.defineProperty(window,'ZXingWASM',{get(){return undefined}, set(v){}, configurable:true});"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]; R={}
        pg=await b.new_page(viewport={"width":1024,"height":1300}); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true; persist()")
        # QR de séance en parties (compressé par la tablette récente)
        parts=await pg.evaluate("(async()=>{const pl=await encodePacket(seancePacket()); return chunkQR(pl,'S',600).map(qrDataURL)})()")
        R['parts QR']=len(parts)
        files=[]
        for i,u in enumerate(parts):
            q=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
            ph=Image.new('RGB',(3264,2448),(180,170,160)); q2=q.resize((1300,1300)); ph.paste(q2,(900,500)); ph=ph.filter(ImageFilter.GaussianBlur(1.2))
            fn=f'/tmp/qrphoto{i}.jpg'; ph.save(fn,quality=82); files.append(fn)
        # CSV Windows-1252 (Excel)
        open('/tmp/classe1252.csv','wb').write("Nom;Prénom;Équipe;VMA\nDupré;Zoé;Rouge;12,5\nNguyễn;Léa;Bleu;11\n".replace("ễ","e").encode('cp1252'))
        # tablette « iOS 12 »
        ctx2=await b.new_context(viewport={"width":768,"height":1024}); pg2=await ctx2.new_page(); pg2.on("pageerror",lambda e:errs.append('ios12:'+str(e)))
        await pg2.add_init_script(IOS12)
        await pg2.goto(f"http://localhost:{PORT}/index.html"); await pg2.wait_for_timeout(1500)
        R['simulation']=await pg2.evaluate("[!!window.createImageBitmap, !!window.DecompressionStream, typeof File.prototype.text, typeof window.ZXingWASM]")
        await pg2.evaluate("closeModal(); S.role='eleve'; persist(); go('receive')"); await pg2.wait_for_timeout(500)
        R['sélecteur photo visible pour le clic']=await pg2.evaluate("(i=>[!!i, getComputedStyle(i).display, i.closest('label')&&i.closest('label').getBoundingClientRect().width>0])(document.querySelector('.scan-photo[multiple]'))")
        for fn in files:
            await pg2.set_input_files('.scan-photo[multiple]', [fn]); await pg2.wait_for_timeout(1500)
            print('photo', fn, await pg2.evaluate("[(document.querySelector('#scan-msg')||{}).textContent, (document.querySelector('.scan-parts')||{}).innerText, ui.view]"))
        R['séance reçue par photos']=await pg2.evaluate("[!!(S.seance&&S.seance.classId), ui.view, (document.querySelector('#scan-msg')||{}).textContent]")
        # import CSV sur l'enseignant « iOS 12 »
        await pg2.evaluate("S.role='prof'; ui.unlocked=true; go('prep','eleves')"); await pg2.wait_for_timeout(300)
        opened=await pg2.evaluate("csvModal(); 'csvModal'"); await pg2.wait_for_timeout(300)
        R['ouverture import']=opened
        if await pg2.evaluate("!!document.querySelector('#impName')"):
            await pg2.fill('#impName','Classe CSV')
        await pg2.set_input_files('#csvFile','/tmp/classe1252.csv'); await pg2.wait_for_timeout(500)
        R['CSV importé']=await pg2.evaluate("[cls().name, cls().students.map(s=>s.prenom+' '+s.nom+' '+(s.equipe||'')+' '+s.vma)]")
        # fichier .json de saisies
        R['erreurs']=errs
        for k,v in R.items(): print(k,'→',json.dumps(v,ensure_ascii=False))
        await b.close()
asyncio.run(main())
