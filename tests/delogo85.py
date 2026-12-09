#!/usr/bin/env python3
"""Effacement des petits logos (virgules, étiquettes) sur les illustrations v8.5 « gaming ».
Pour chaque zone : d = tout ce qui tranche sur le tissu, w = blanc/gris clair, y = jaune-citron ; puis reconstruction du tissu autour."""
import cv2, numpy as np, sys, os
SRC, DST = sys.argv[1], sys.argv[2]
Z = {
 "ct-contrat.jpg": [(898, 368, 942, 400, "d"), (1056, 342, 1108, 378, "d")],
 "ex-educatifs.jpg": [(226, 492, 270, 562, "w"), (462, 446, 500, 488, "y"), (540, 586, 566, 606, "y")],
 "ex-mobilite.jpg": [(645, 598, 690, 614, "d")],
 "fa-balade.jpg": [(230, 600, 260, 624, "d"), (890, 596, 910, 614, "d")],
 "fa-objectif.jpg": [(598, 590, 630, 610, "d")],
 "ex-marche.jpg": [(219, 193, 237, 207, "w"), (789, 334, 809, 346, "w")],
 "ex-progressive.jpg": [(732, 270, 763, 284, "d")],
 "ex-lente.jpg": [(676, 280, 702, 293, "d")],
 # série « 9 corrections »
 "w-echauffement.jpg": [(104, 743, 142, 766, "d"), (588, 176, 609, 190, "d"), (663, 177, 689, 191, "d")],
 "s-premiers.jpg": [(388, 245, 407, 260, "d")],
}
if len(sys.argv) > 3:
    Z = {k: v for k, v in Z.items() if k in sys.argv[3].split(",")}
for f, boxes in Z.items():
    if not os.path.exists(os.path.join(SRC, f)):
        continue
    im = cv2.imread(os.path.join(SRC, f)); med = cv2.medianBlur(im, 21); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); mask = np.zeros(im.shape[:2], np.uint8)
    for (x0, y0, x1, y1, k) in boxes:
        H, S, V = [c[y0:y1, x0:x1].astype(int) for c in cv2.split(hsv)]
        if k == "d":
            m = np.abs(im[y0:y1, x0:x1].astype(int) - med[y0:y1, x0:x1].astype(int)).max(2) > 22
        else:
            m = ((S < 90) & (V > 120)) if k == "w" else ((H > 15) & (H < 45) & (S > 90) & (V > 110))
        mask[y0:y1, x0:x1] |= (m.astype(np.uint8) * 255)
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
    out = cv2.inpaint(im, mask, 4, cv2.INPAINT_TELEA)
    cv2.imwrite(os.path.join(DST, f), out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f, int(mask.sum() / 255), "px")
