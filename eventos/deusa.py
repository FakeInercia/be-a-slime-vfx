import cv2,numpy as np
from PIL import Image
im=cv2.imread('ref.jpg')
P=np.array([(350,262),(362,215),(440,140),(500,85),(590,50),(660,42),(740,55),(815,100),(862,150),(872,205),(860,240),(828,250),(850,310),(900,345),(960,395),(1000,450),(1014,520),(1006,580),(985,590),(965,540),(935,600),(905,625),(890,620),(925,690),(905,725),(800,745),(700,735),(580,730),(480,745),(350,735),(280,730),(140,715),(142,685),(180,660),(240,655),(236,620),(270,592),(318,580),(275,480),(280,435),(335,380),(400,335),(400,280)])
m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8)
cv2.fillPoly(m,[P],cv2.GC_PR_FGD)
inner=np.zeros_like(m);cv2.fillPoly(inner,[P],255);inner=cv2.erode(inner,np.ones((25,25)))
m[inner>0]=cv2.GC_FGD
b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(im,m,None,b,f,5,cv2.GC_INIT_WITH_MASK)
M=((m==1)|(m==3)).astype(np.uint8)
# contorno azul-escuro do fundo nao conta
S=6.0;w,h=int(1024/S),int(768/S)
sm=cv2.resize(cv2.bilateralFilter(im,9,40,9),(w,h),interpolation=cv2.INTER_AREA)
ma=cv2.resize(M.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.55
n,l,st,_=cv2.connectedComponentsWithStats(ma.astype(np.uint8),connectivity=4);ma=l==(1+st[1:,4].argmax())
rgb=cv2.cvtColor(sm,cv2.COLOR_BGR2RGB)
hsv=cv2.cvtColor(sm,cv2.COLOR_BGR2HSV).astype(float);hsv[...,1]=np.clip(hsv[...,1]*1.08,0,255);rgb=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)
px=rgb[ma].astype(np.float32)
_,lab,cen=cv2.kmeans(px,26,None,(3,60,.5),4,cv2.KMEANS_PP_CENTERS)
out=np.zeros((h+2+14,w+2,4),np.uint8);ys,xs=np.where(ma)
out[ys+15,xs+1,:3]=cen[lab.ravel()];out[ys+15,xs+1,3]=255
a=out[...,3]>0
d=a.copy();d[1:]|=a[:-1];d[:-1]|=a[1:];d[:,1:]|=a[:,:-1];d[:,:-1]|=a[:,1:]
out[d&~a]=(58,20,92,255)
img=Image.fromarray(out);np.save('d.npy',out)
img=img.crop(img.getbbox());print(img.size);img.save('deusa_raw.png')
bg=Image.new('RGBA',img.size,(40,30,70,255));bg.alpha_composite(img);bg.resize((img.width*7,img.height*7),0).save('v.png')
