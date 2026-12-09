# Réembarque le dictionnaire anglais (après ajout de phrases dans tests/i18n/extra.json)
import sys,json,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
D=json.load(open('/home/claude/i18n/en.json',encoding='utf-8')); D={k:v for k,v in D.items() if k!=v}
js=json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
a=s.index('<script type="application/json" id="i18nEn">')+len('<script type="application/json" id="i18nEn">'); b=s.index('</script>',a)
s=s[:a]+js+s[b:]; open(p,'w',encoding='utf-8').write(s); print('ok',len(D))
