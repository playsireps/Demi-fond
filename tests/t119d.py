import asyncio,json
from playwright.async_api import async_playwright
IOS12=open('/tmp/t119.py').read().split('IOS12="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); errs=[]
        ctx=await b.new_context(viewport={"width":768,"height":1024}); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.add_init_script(IOS12)
        await pg.goto("http://localhost:8797/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        pk=await pg.evaluate("JSON.stringify(seancePacket())")
        open('/tmp/seance.json','w').write(pk)
        await pg.evaluate("S.role='eleve'; persist(); go('receive')"); await pg.wait_for_timeout(400)
        await pg.set_input_files('#pktFile','/tmp/seance.json'); await pg.wait_for_timeout(800)
        print('séance par fichier .json (sans File.text)', await pg.evaluate("[!!(S.seance&&S.seance.classId), ui.view]"), errs)
        await b.close()
asyncio.run(main())
