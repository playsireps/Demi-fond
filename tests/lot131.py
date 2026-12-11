# 8.8.4 · Rendu différé après une saisie (attendu de la classe, course, évaluation) : évite l'erreur quand le champ perd le focus pendant le rendu
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
n=0
for key in ['if (d.attc) {','if (d.evall) {','if (d.evs) {','if (d.ckcourse) {']:
    a=s.index(key); b=s.index('return;\n    }',a)
    blk=s[a:b]; old='''        const sy = scrollY;
        render();
        scrollTo(0, sy);
'''
    assert blk.count(old)==1,(key)
    blk=blk.replace(old,'''        const sy = scrollY;
        setTimeout(() => { render(); scrollTo(0, sy); }, 0);
'''); s=s[:a]+blk+s[b:]; n+=1
open(p,'w',encoding='utf-8').write(s); print('ok',n)
