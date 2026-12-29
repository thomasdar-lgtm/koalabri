"""Convertit fin2/*.png en webp dans l'appli : 1080 de large (taille réelle à l'écran, sinon c'est flou), légère accentuation.
usage : VOULUES="nouvelles images" publier.py <dossier img> <images clés pour la liste…>"""
from PIL import Image,ImageFilter
import glob,os,sys
W=sys.argv[1];n=0;V=set((os.environ.get('VOULUES') or '').split());os.makedirs(W+'/mini',exist_ok=True)
def nette(m,l):
    a=m.getchannel('A');m=m.resize((l,l*5//8),Image.LANCZOS);a=m.getchannel('A');c=m.convert('RGB').filter(ImageFilter.UnsharpMask(1.0,45,2));c.putalpha(a);return c
for f in sorted(glob.glob('/home/claude/atelier/fin2/*.png')):
    b=os.path.basename(f)[:-4];o=f'{W}/{b}.webp'
    if not os.path.exists(o) and b not in V:continue   # image inutilisée
    m=Image.open(f).convert('RGBA');nette(m,1080).save(o,quality=88,alpha_quality=90,method=5);n+=os.path.getsize(o)
    if b in sys.argv[2:]:nette(m,480).save(f'{W}/mini/{b}.webp',quality=88,method=5)
print(round(n/1e6,2),'Mo')
