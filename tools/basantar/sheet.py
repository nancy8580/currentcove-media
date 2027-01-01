import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'_*.jpg'));n=len(fs);cols=int(sys.argv[3]) if len(sys.argv)>3 else 5
w,h=270,480;rows=(n+cols-1)//cols;S=Image.new('RGB',(cols*w,rows*h))
for i,f in enumerate(fs):S.paste(Image.open(f).resize((w,h)),((i%cols)*w,(i//cols)*h))
S.save(sys.argv[2],quality=88)
