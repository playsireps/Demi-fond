import json,glob,os,re
T=json.load(open('/tmp/el_tpl.json'))
D={}; bad=[]
for f in sorted(glob.glob('/home/claude/i18n/en_*.txt')):
    st=int(os.path.basename(f)[3:6])*1 if False else int(re.search(r'en_(\d+)',f).group(1))
    L=open(f,encoding='utf-8').read().rstrip('\n').split('\n')
    for i,en in enumerate(L):
        fr=T[st+i]
        if fr.count('§')!=en.count('§') or fr.count('¤')!=en.count('¤'): bad.append((st+i,fr,en))
        D[fr]=en
    print(os.path.basename(f), st, len(L), '→ jusqu\'à', st+len(L)-1, '| contrôle :', T[st+len(L)-1][:50])
print('total',len(D),'/',len(T),'erreurs repères',bad[:10])
json.dump(D,open('/home/claude/i18n/en.json','w'),ensure_ascii=False)
