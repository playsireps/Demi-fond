# 8.9.0 · Fréquence cardiaque par caméra : premier pic fort de l'autocorrélation (évite de compter un battement sur deux) ; FC max calculée enregistrée
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    if (!lag)
        return null;
    /* affinage parabolique autour du pic */''','''    if (!lag)
        return null;
    /* premier pic local assez fort : un multiple de la période donnerait la moitié de la fréquence */
    for (let L = lo + 1; L < lag; L++)
        if (ac[L] != null && ac[L - 1] != null && ac[L + 1] != null && ac[L] >= ac[L - 1] && ac[L] >= ac[L + 1] && ac[L] >= 0.8 * best) {
            lag = L;
            best = ac[L];
            break;
        }
    /* affinage parabolique autour du pic */''')
sub('''            const D = cnStu(me.id), r = parseNum(F.rest), m = parseNum(F.max);''','''            const D = cnStu(me.id), r = parseNum(F.rest), ag = fcAge(me), m = parseNum(F.max) || (ag ? Math.round(208 - 0.7 * ag) : null);''')
open(p,'w',encoding='utf-8').write(s); print('ok')
