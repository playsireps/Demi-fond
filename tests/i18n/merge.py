import json
D=json.load(open('en.json'))
M=json.load(open('/tmp/miss2.json'))
L=(open('ex_000.txt').read().rstrip('\n').split('\n'))+(open('ex_250.txt').read().rstrip('\n').split('\n'))
assert len(L)==len(M),(len(L),len(M))
bad=[(f,e) for f,e in zip(M,L) if f.count('§')!=e.count('§') or f.count('¤')!=e.count('¤')]
print('repères',bad)
n=0
for f,e in zip(M,L):
    f=f.replace('\\n',' ').strip(); f=' '.join(f.split())
    if f not in D: D[f]=e; n+=1
D.update(json.load(open('extra.json')))
for k in [k for k in D if 'Classe exemple' in k]:
    v=D.pop(k)
    if 'Sample class' in v and k.count('Classe exemple')==v.count('Sample class') and '¤' not in k:
        D[k.replace('Classe exemple','¤')]=v.replace('Sample class','¤')
json.dump(D,open('en.json','w'),ensure_ascii=False)
print('ajoutés',n,'total',len(D))
