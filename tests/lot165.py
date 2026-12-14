# 8.13.0 · « Je cours » sur téléphone : l'échelle de ressenti du carnet passe à la ligne
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''\n.sp-time{''','''\n.ep2-run{min-width:0;width:100%;box-sizing:border-box}.ep2-run>*{min-width:0}.cn-during{min-width:0;max-width:100%;overflow-x:auto}.cn-during .seg{max-width:100%}.cn-during .seg button{white-space:normal;max-width:100%}.cn-during .cn-ser{min-width:0}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
