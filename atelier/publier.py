"""Convertit fin/*.png en webp dans l'appli (tout sauf les essais)."""
from PIL import Image
import glob,os,sys
W=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app/src/main/assets/www/img');n=0
for f in sorted(glob.glob('/home/claude/atelier/fin/*.png')):
    b=os.path.basename(f)[:-4]
    if b.startswith(('mdessus','mrelief','mtient','bb0')):continue
    o=f'{W}/{b}.webp';Image.open(f).save(o,quality=82,alpha_quality=80,method=6);n+=os.path.getsize(o)
print(round(n/1e6,2),'Mo')
