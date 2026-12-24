"""Makes the giving photo from https://www.pexels.com/photo/6359436/ (Pexels License) and takes the shop sticker, with its phone number, off the pot.
python site/source/giving_photo.py            Needs opencv."""
import cv2,numpy as np
from PIL import Image
im=np.array(Image.open('originals/giving-pexels-6359436.jpg').convert('RGB').resize((1500,1000),Image.LANCZOS))
m=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(m,(908,729),(37,34),0,0,360,255,-1); cv2.ellipse(m,(936,712),(11,14),0,0,360,255,-1)
src=np.roll(im,(-62,8),(0,1)); y,x=np.where(m>0); c=(int((x.min()+x.max())//2),int((y.min()+y.max())//2))
k=cv2.GaussianBlur(m,(9,9),0)[...,None]/255.             # taken first: seamlessClone changes the mask it is given
a=cv2.inpaint(im,m,5,cv2.INPAINT_NS); b=cv2.seamlessClone(src,im,m.copy(),c,cv2.NORMAL_CLONE)
mix=(b*.6+a*.4)
Image.fromarray((mix*k+im*(1-k)).astype(np.uint8)).save('site/img/photos/giving.avif',quality=58)
