import re, json, csv, html
s=open('/home/claude/src/work83/index.html',encoding='utf-8').read()
d=json.load(open('/home/claude/ux/crawl.json'))
# fonctions englobantes : positions des "function nom(" de niveau quelconque
funcs=[(m.start(),m.group(1)) for m in re.finditer(r'\bfunction ([A-Za-z0-9_$]+)\s*\(',s)]
starts=[f[0] for f in funcs]
import bisect
def encl(pos):
    i=bisect.bisect_right(starts,pos)-1
    return funcs[i][1] if i>=0 else '?'
occ={}
for m in re.finditer(r'data-action=\\?"([a-zA-Z0-9_]+)\\?"',s):
    a=m.group(1); occ.setdefault(a,[]).append(m.start())
# libellé statique : texte du bouton qui suit
def label_at(pos):
    seg=s[pos:pos+600]; j=seg.find('>'); seg=seg[j+1:]
    k=seg.find('</button>');
    if k<0: k=seg.find('</'); 
    t=re.sub(r'\$\{[^}]*\}','…',seg[:k]); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(' '.join(t.split()))
    return t[:70]
# libellés et écrans dynamiques
dyn={}
for k,r in d.items():
    if k.startswith('_'): continue
    for b in r['btns']:
        if b['a']:
            e=dyn.setdefault(b['a'],{'scr':set(),'lab':set(),'z':set()}); e['scr'].add(k); e['z'].add(b['z'])
            if b['t']: e['lab'].add(b['t'])
# blocs du répartiteur
disp_start=s.find('const a = el.dataset.action, sid = el.dataset.sid;')
body=s[disp_start:]
blocks={}
for m in re.finditer(r'case "([a-zA-Z0-9_]+)":',body):
    blocks.setdefault(m.group(1),m.start())
cases=sorted(blocks.items(),key=lambda x:x[1])
def block(a):
    if a not in blocks: 
        # if/else chain
        m=re.search(r'a === "'+a+r'"',body); 
        return body[m.start():m.start()+1500] if m else ''
    p=blocks[a]; nxt=[c[1] for c in cases if c[1]>p]
    q=p+20
    # aller jusqu'au prochain case portant du code (sauter les case groupés)
    for n in nxt:
        if body[q:n].strip().count('\n')>1 or len(body[q:n].strip())>40: break
        q=n+20
    end=min([n for n in nxt if n>q] or [q+1500])
    return body[p:end][:4000]
DATA=[('S.settings','réglages (piste, courses, sons, barème)'),('cls()','classe active'),('students','élèves'),('race(','course en cours'),('raceFor','courses de la classe'),
('S.history','historique'),('perso(','espace personnel'),('pin','code enseignant'),('QR','QR'),('startScan','QR'),('evalCurrent','résultats calculés'),('pil','piliers / maîtrise'),
('vma','VMA'),('targets','contrats'),('pj','projet élève'),('carnet','carnet'),('chrono','chronomètre'),('csv','export CSV'),('print','impression / PDF'),('localStorage','stockage'),('backup','sauvegarde')]
def data_used(a):
    b=block(a)+' '+' '.join(s[p-300:p+300] for p in occ.get(a,[])[:1])
    out=[]
    for k,v in DATA:
        if k.lower() in b.lower() and v not in out: out.append(v)
    return ', '.join(out[:5])
rows=[]
for a in sorted(occ):
    fs=sorted({encl(p) for p in occ[a]})
    e=dyn.get(a)
    labs=sorted(e['lab'],key=len)[:2] if e else []
    lab=' / '.join(labs) if labs else label_at(occ[a][0])
    rows.append({'action':a,'libelle':lab,'ecrans_enseignant':' ; '.join(sorted(e['scr'])) if e else '','zone':','.join(sorted(e['z'])) if e else '',
      'fonctions_affichage':', '.join(fs[:4]),'donnees':data_used(a),'vu_en_exploration':'oui' if e else 'non'})
json.dump(rows,open('/home/claude/ux/rows.json','w'),ensure_ascii=False)
print(len(rows), sum(1 for r in rows if r['vu_en_exploration']=='oui'))
