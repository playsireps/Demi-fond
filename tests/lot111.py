# 8.7.0-alpha · numéro de version
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
sub('Version 8.6.0-alpha · ⓘ','Version 8.7.0-alpha · ⓘ')
sub('version: "8.6.0-alpha", date: "9 décembre 2026"','version: "8.7.0-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
