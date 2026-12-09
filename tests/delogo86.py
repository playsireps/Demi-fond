#!/usr/bin/env python3
"""Effacement des petits logos sur les deux images fournies le 9 décembre à 13 h 56 (famille au bord du lac, élèves sur la piste)."""
import cv2, numpy as np, sys
def clean(src, dst, boxes):
    im = cv2.imread(src); med = cv2.medianBlur(im, 21); mask = np.zeros(im.shape[:2], np.uint8)
    for (x0, y0, x1, y1) in boxes:
        d = np.abs(im[y0:y1, x0:x1].astype(int) - med[y0:y1, x0:x1].astype(int)).max(2)
        mask[y0:y1, x0:x1] |= ((d > 28).astype(np.uint8) * 255)
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
    cv2.imwrite(dst, cv2.inpaint(im, mask, 4, cv2.INPAINT_TELEA), [cv2.IMWRITE_JPEG_QUALITY, 95])
FAM = [(888,602,912,622),(1155,598,1180,618),(1320,572,1348,592),(1408,628,1426,652),(1562,588,1590,610),(358,604,386,640),
       (268,828,296,850),(470,830,498,852),(993,826,1022,848),(1185,828,1214,850),(1428,796,1454,818),
       (1008,252,1040,272),(472,288,502,306),(732,324,762,342),(1296,336,1326,354),(250,340,276,356),(1580,306,1602,326),(1580,341,1602,364)]
PIS = [(568,546,602,572),(652,540,682,562),(650,354,692,376),(878,498,906,520),(464,366,490,384),(482,436,500,458),
       (1608,292,1634,312),(1610,334,1642,350),(1628,420,1650,440),(1576,556,1600,576),(638,852,668,872),(988,906,1020,926),(1008,348,1032,366)]
clean(sys.argv[1], sys.argv[3], FAM)
clean(sys.argv[2], sys.argv[4], PIS)
