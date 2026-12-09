import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":768,"height":1024}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html"); await pg.wait_for_timeout(1200)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        pkt=await pg.evaluate("JSON.stringify(seancePacket())")
        await pg.evaluate(f"S.role='eleve'; applySeance({pkt}); persist(); go('reglEl')"); await pg.wait_for_timeout(200)
        await pg.click("[data-action=langSet][data-v=en]"); await pg.wait_for_timeout(300)
        r=await pg.evaluate("({h2:$('#main h2').innerText, lang:document.documentElement.lang, top:$('#topbar').innerText.replace(/\\s+/g,' ').slice(0,120), S:S.lang})")
        print('EN réglages',r)
        await pg.evaluate("go('home')"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/en_home.png")
        print('EN accueil',await pg.evaluate("$('#main').innerText.replace(/\\s+/g,' ').slice(0,300)"))
        print('voix',await pg.evaluate("trText('Ce que j\\'apprends aujourd\\'hui. Je pose le pied sous mon corps pour courir plus légèrement. Phase suivante')"))
        await pg.evaluate("toast('Contrat atteint')"); await pg.wait_for_timeout(100)
        print('toast',await pg.evaluate("[...document.querySelectorAll('.toast')].map(t=>t.textContent)"))
        await pg.evaluate("go('tQuizList')"); await pg.wait_for_timeout(200); await pg.screenshot(path="/tmp/en_quiz.png")
        # persistance après rechargement
        await pg.reload(); await pg.wait_for_timeout(1200)
        print('rechargé',await pg.evaluate("({lang:S.lang, h:document.documentElement.lang, t:$('#main').innerText.slice(0,80)})"))
        # mode enseignant : français
        await pg.evaluate("S.role='prof'; ui.unlocked=true; go('uni','params')"); await pg.wait_for_timeout(300)
        print('prof',await pg.evaluate("({h:document.documentElement.lang, t:$('#main').innerText.replace(/\\s+/g,' ').slice(0,120), top:$('#topbar').innerText.replace(/\\s+/g,' ').slice(0,80)})"))
        # retour élève puis français
        await pg.evaluate("S.role='eleve'; go('reglEl')"); await pg.wait_for_timeout(300)
        await pg.click("[data-action=langSet][data-v=fr]"); await pg.wait_for_timeout(300)
        print('FR',await pg.evaluate("({h:document.documentElement.lang, h2:$('#main h2').innerText, top:$('#topbar').innerText.replace(/\\s+/g,' ').slice(0,80)})"))
        print('erreurs',errs); await b.close()
asyncio.run(main())
