import asyncio, json, sys
from playwright.async_api import async_playwright
G=lambda v,s=None: f'#main [data-action="go"][data-view="{v}"]'+(f'[data-sub="{s}"]' if s else '')
T=lambda v,s: f'.tabs [data-view="{v}"][data-sub="{s}"]'
NAV=lambda lab: f'#profNav .pn:has-text("{lab}")'
OLD={ # départ : menu enseignant (accueil après déverrouillage en 8.0.2)
 "Créer une classe":(["#main [data-action=classNew]"],None),
 "Préparer une séquence":([G("prep","piste"),T("prep","prog")],("prep","prog")),
 "Construire une leçon (séquence + courses)":([G("prep","piste"),T("prep","prog"),T("prep","courses")],("prep","courses")),
 "Individualiser les attendus (écran Contrats)":([G("prep","eleves"),T("projet","contrats")],("projet","contrats")),
 "Consulter les projets élèves":([G("prep","eleves"),T("projet","eleve")],("projet","eleve")),
 "Lancer une course (ouvrir le chrono)":([G("course")],("course",None)),
 "Évaluer (fin de cycle)":([G("piliers"),T("piliers","saisie")],("piliers","saisie")),
 "Produire un bilan PDF (ouvrir l'écran)":([G("bilans"),T("bilans","export")],("bilans","export")),
 "Récupérer les saisies élèves":([G("echange","qr"),T("echange","recup")],("echange","recup")),
}
NEW={ # départ : cockpit « Ma leçon du jour »
 "Créer une classe":(["#main [data-action=classNew]"],None),
 "Préparer une séquence":([NAV("Leçons")],("prep","prog")),
 "Construire une leçon (séquence + courses)":([NAV("Leçons"),T("prep","courses")],("prep","courses")),
 "Individualiser les attendus (écran Contrats)":([G("projet","contrats")],("projet","contrats")),
 "Consulter les projets élèves":([G("projet","eleve")],("projet","eleve")),
 "Lancer une course (ouvrir le chrono)":([NAV("Chrono")],("course",None)),
 "Évaluer (fin de cycle)":([G("piliers","saisie")],("piliers","saisie")),
 "Produire un bilan PDF (ouvrir l'écran)":([G("bilans","export")],("bilans","export")),
 "Récupérer les saisies élèves":([G("echange","recup")],("echange","recup")),
}
# Parcours depuis un écran de résultats (bilans/synthese) : revenir préparer la leçon suivante / revenir au chrono
OLD2={"Préparer la leçon suivante (depuis les résultats)":(['#tbNav [data-view="menu"]',G("prep","piste"),T("prep","prog")],("prep","prog")),
      "Revenir au chrono (depuis les résultats)":(['#tbNav [data-view="menu"]',G("course")],("course",None))}
NEW2={"Préparer la leçon suivante (depuis les résultats)":([NAV("Leçons")],("prep","prog")),
      "Revenir au chrono (depuis les résultats)":([NAV("Chrono")],("course",None))}
async def run(port, J, J2, start):
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1024,"height":1366})
        await pg.goto(f"http://localhost:{port}/index.html"); await pg.wait_for_timeout(1500)
        await pg.evaluate("closeModal(); S.role='prof'; ui.unlocked=true;")
        for jj,st in [(J,start),(J2,("bilans","synthese"))]:
            for name,(seq,target) in jj.items():
                await pg.evaluate(f"closeModal(); go({json.dumps(st[0])},{json.dumps(st[1])})"); await pg.wait_for_timeout(300)
                screens=0; prev=await pg.evaluate("ui.view+'/'+ui.sub")
                for sel in seq:
                    await pg.click(sel, timeout=4000); await pg.wait_for_timeout(250)
                    cur=await pg.evaluate("ui.view+'/'+ui.sub")
                    if cur!=prev: screens+=1
                    prev=cur
                ok=True
                if target:
                    v,s=await pg.evaluate("[ui.view,ui.sub]"); ok=(v==target[0] and (target[1] is None or s==target[1]))
                else:
                    ok=await pg.evaluate("!!document.querySelector('.modal, #modalRoot *')")
                out[name]={"clics":len(seq),"changements_ecran":screens,"atteint":ok}
                await pg.evaluate("closeModal&&closeModal()")
        await b.close()
    return out
async def main():
    a=await run(8783,OLD,OLD2,("menu",None)); b=await run(8784,NEW,NEW2,("home",None))
    print(json.dumps({"8.0.2":a,"8.1.0-alpha":b},ensure_ascii=False,indent=0))
    json.dump({"8.0.2":a,"8.1.0-alpha":b},open('/home/claude/ux/parcours.json','w'),ensure_ascii=False,indent=1)
asyncio.run(main())
