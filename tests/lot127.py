# 8.8.3 · L'aperçu de la tablette élève garde les aides dépliées, comme sur la tablette
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        if (h.classList.contains("hint-fold") || (h.textContent || "").length < 110)
            return;''','''        if (h.classList.contains("hint-fold") || (h.textContent || "").length < 110 || (h.closest && h.closest(".cn-pv-in")))
            return;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
