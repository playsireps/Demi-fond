import sys, json, cv2, numpy as np
from PIL import Image, ImageDraw
# (fichier, [(x, y, rayon), ...]) en coordonnées du JPEG fourni
M = {
 "accueil-heros": [(183,496,22),(215,478,10)],
 "chap-apres":    [(123,336,14),(145,310,8)],
 "chap-avant":    [(93,258,12)],
 "chap-pendant":  [(270,238,12),(357,280,11)],
 "fa-relais":     [(78,152,6),(123,158,10)],
 "s-coach":       [(258,200,14),(349,201,13)],
 "s-ensemble":    [(308,256,11),(548,323,12),(567,320,5)],
 "s-pause":       [(285,243,10),(354,228,9)],
 "r-courir":      [(464,153,11),(525,153,10)],
 "s-conversation":[(463,262,12),(480,268,6)],
 "r-prep":        [(218,77,9)],
}
src, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
if mode == "preview":
    tiles=[]
    for f, pts in M.items():
        im=Image.open(f"{src}/{f}.jpg").convert("RGB")
        for (x,y,r) in pts:
            R=r*3; box=(max(0,x-R),max(0,y-R),x+R,y+R)
            a=im.crop(box).resize((160,160)); d=ImageDraw.Draw(a)
            sx=160/(box[2]-box[0]); cx,cy=(x-box[0])*sx,(y-box[1])*sx
            d.ellipse((cx-r*sx,cy-r*sx,cx+r*sx,cy+r*sx),outline=(255,0,0),width=2)
            tiles.append((f,a))
    W=8; s=Image.new("RGB",(W*160,((len(tiles)+W-1)//W)*175),"white"); dd=ImageDraw.Draw(s)
    for i,(f,a) in enumerate(tiles):
        x,y=(i%W)*160,(i//W)*175; s.paste(a,(x,y)); dd.text((x+2,y+161),f,fill="black")
    s.save(out)
else:
    for f, pts in M.items():
        img=cv2.imread(f"{src}/{f}.jpg"); mask=np.zeros(img.shape[:2],np.uint8)
        for (x,y,r) in pts: cv2.circle(mask,(x,y),r,255,-1)
        res=cv2.inpaint(img,mask,5,cv2.INPAINT_TELEA)
        cv2.imwrite(f"{out}/{f}.png",res)
    print(json.dumps(list(M)))
