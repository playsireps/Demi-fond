# 8.7.6 · Vieux iPad (iOS 12) : import CSV et JSON, photos de QR
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# 1. Sélecteurs de fichiers : plus d'attribut « hidden » (display:none) ni de filtre d'extension pour les fichiers texte,
#    qui empêchent le choix du fichier sur les anciens iPad.
def fix(m):
    t=m.group(0)
    t=t.replace(' hidden','')
    if not re.search(r'accept="(image|audio)',t):
        t=re.sub(r' accept="[^"]*"','',t)
    if 'class="' in t: t=t.replace('class="','class="file-hid ',1)
    else: t=t.replace('<input type="file"','<input type="file" class="file-hid"',1)
    return t
n0=len(re.findall(r'<input type="file"[^>]*>',s))
s=re.sub(r'<input type="file"[^>]*>',fix,s)
assert s.count('file-hid')>=n0, n0
sub('''.pj-ser{''','''.file-hid{position:absolute!important;left:0;top:0;width:1px!important;height:1px!important;opacity:0;overflow:hidden;pointer-events:none}label.btn{position:relative}
.pj-ser{''')
# 2. Lecture d'un fichier texte compatible iOS 12 (pas de File.text()), avec repli Windows-1252 pour les CSV d'Excel
sub('''async function importPacketFile(file) {
    try {
        const o = JSON.parse(await file.text());''','''/* 8.7.6 · Lecture de fichier texte : FileReader (File.text() n'existe pas avant iOS 14) ; si des caractères
   sont illisibles (CSV enregistré par Excel en Windows-1252), relecture dans cet encodage. */
function readFileText(file) {
    const rd = enc => new Promise((res, rej) => { const fr = new FileReader(); fr.onload = () => res(String(fr.result || "")); fr.onerror = () => rej(fr.error || new Error("Fichier illisible")); if (enc)
        fr.readAsText(file, enc);
    else
        fr.readAsText(file); });
    return rd().then(t => t.indexOf("\\uFFFD") >= 0 ? rd("windows-1252").catch(() => t) : t).then(t => t.replace(/^\\uFEFF/, ""));
}
async function importPacketFile(file) {
    try {
        const o = JSON.parse(await readFileText(file));''')
sub('''    if (t.id === "csvFile" && t.files[0]) {
        const r = new FileReader();
        r.onload = () => { $("#csvText").value = r.result; doImport(r.result); };
        r.readAsText(t.files[0]);
        return;
    }''','''    if (t.id === "csvFile" && t.files[0]) {
        const f = t.files[0];
        readFileText(f).then(txt => { t.value = ""; const ta = $("#csvText"); if (ta)
            ta.value = txt; doImport(txt); }).catch(e => toast("⚠️ Fichier illisible : " + ((e && e.message) || "") + " Vous pouvez aussi coller le contenu du fichier dans la zone de texte."));
        return;
    }''')
# 3. Photos de QR : chargement par adresse locale (moins de mémoire que le data URL), réduction, messages d'erreur
sub('''    const loadImg = f => new Promise((res, rej) => { const fr = new FileReader(); fr.onload = () => { const im = new Image(); im.onload = () => res(im); im.onerror = rej; im.src = fr.result; }; fr.onerror = rej; fr.readAsDataURL(f); });''',
'''    const loadImg = f => new Promise((res, rej) => {
        const viaReader = () => { const fr = new FileReader(); fr.onload = () => { const im = new Image(); im.onload = () => res(im); im.onerror = () => rej(new Error("Image illisible (format non pris en charge)")); im.src = fr.result; }; fr.onerror = () => rej(new Error("Photo illisible")); fr.readAsDataURL(f); };
        if (window.URL && URL.createObjectURL) {
            const u = URL.createObjectURL(f), im = new Image();
            im.onload = () => { res(im); setTimeout(() => { try {
                URL.revokeObjectURL(u);
            }
            catch (e) { } }, 5000); };
            im.onerror = () => { try {
                URL.revokeObjectURL(u);
            }
            catch (e) { } viaReader(); };
            im.src = u;
        }
        else
            viaReader();
    });''')
sub('''        const fs = Array.prototype.slice.call(e.target.files || []);
        e.target.value = "";
        if (!fs.length)
            return;
        let found = 0;''','''        const fs = Array.prototype.slice.call(e.target.files || []);
        if (!fs.length)
            return;
        let found = 0, lastErr = "";''')
sub('''            catch (err) { }
        }
        if (!found)
            msg.textContent = "⚠️ QR non trouvé sur la photo : recommencez en cadrant le QR bien net, en entier.";''','''            catch (err) {
                lastErr = (err && err.message) || "";
                if (/QR|tablette|séance|saisies|Fichier/i.test(lastErr))
                    toast("⚠️ " + lastErr);
            }
        }
        try {
            e.target.value = "";
        }
        catch (er) { }
        if (!found)
            msg.textContent = "⚠️ QR non trouvé sur la photo : recommencez en cadrant le QR bien net, en entier, sans reflet." + (lastErr ? " (" + lastErr + ")" : "");''')
sub('''            return decodeImageSource(pcv, pcv.width, pcv.height, document.createElement("canvas"), document.createElement("canvas").getContext("2d"), 0, true);''','''            const wcv = document.createElement("canvas");
            return decodeImageSource(pcv, pcv.width, pcv.height, wcv, wcv.getContext("2d"), 0, true);''')
sub('Version 8.7.5-alpha · ⓘ','Version 8.7.6-alpha · ⓘ')
sub('version: "8.7.5-alpha", date: "9 décembre 2026"','version: "8.7.6-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok', n0)
