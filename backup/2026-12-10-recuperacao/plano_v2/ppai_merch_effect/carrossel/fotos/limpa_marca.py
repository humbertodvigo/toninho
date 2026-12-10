import cv2,numpy as np
im=cv2.imread('gerada_pecas_v2.jpg')
H,W=im.shape[:2]
py,px=16,16
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
bg=(g>150).astype(np.uint8)
bg=cv2.erode(bg,np.ones((7,7),np.uint8)).astype(bool)
out=im.astype(np.float32).copy()
for c in range(3):
    ch=im[:,:,c]
    loc=cv2.medianBlur(ch,9).astype(np.float32)
    d=ch.astype(np.float32)-loc
    off=np.zeros((py,px))
    for a in range(py):
        for b in range(px):
            m=bg[a::py,b::px]
            v=d[a::py,b::px][m]
            off[a,b]=np.median(v) if v.size>20 else 0
    off-=np.median(off)
    tile=np.tile(off,(H//py+1,W//px+1))[:H,:W]
    out[:,:,c]-=tile
out=np.clip(out,0,255).astype(np.uint8)
cv2.imwrite('pecas_sem_marca.png',out)
cv2.imwrite('/tmp/cmp.png',np.hstack([im[0:250,250:750],out[0:250,250:750]]))
cv2.imwrite('/tmp/cmp2.png',np.hstack([im[250:600,700:1100],out[250:600,700:1100]]))
