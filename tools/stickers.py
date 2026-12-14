# Photo pieces for each city: the landmark in one ink, and die-cut stickers. Run from tools/: python3 stickers.py bengaluru
from PIL import Image,ImageFilter,ImageEnhance,ImageOps,ImageChops
import random,sys
P="photos/";O=f"../art/{sys.argv[1]}/"
def trim(im): return im.crop(im.getchannel("A").point(lambda a:255*(a>40)).getbbox())
def landmark(src,out_name,ink_rgb,paper,lift=30):
    g=trim(Image.open(P+src+".png").convert("RGBA"));g=g.resize((1000,round(g.height*1000/g.width)),Image.LANCZOS)
    a=g.getchannel("A");l=ImageOps.autocontrast(Image.composite(g.convert("L"),Image.new("L",g.size,128),a),cutoff=2)
    flat=l.filter(ImageFilter.GaussianBlur(28));px=l.load();fl=flat.load();al=a.load();random.seed(4)
    ink=Image.new("L",g.size,0);ip=ink.load()
    for y in range(g.height):
        for x in range(g.width):
            if al[x,y]<110: continue
            v=(px[x,y]-fl[x,y])*1.9+fl[x,y]*.75+lift; ip[x,y]=255 if v<112+random.randint(-34,34) else 0
    ink=ink.filter(ImageFilter.GaussianBlur(.7)).point(lambda v:max(0,min(255,(v-70)*3)))
    out=Image.new("RGBA",g.size,(*ink_rgb,0));out.putalpha(ink)
    body=Image.new("RGBA",g.size,(*paper,0));body.putalpha(a.point(lambda v:255 if v>110 else 0));body.alpha_composite(out);body.save(O+out_name+".webp",quality=86)
def sticker(n,o,w,crop=None,rim=11):
    im=Image.open(P+n+".png").convert("RGBA")
    if crop: im=im.crop([round(c*s) for c,s in zip(crop,(im.width,im.height)*2)])
    im=trim(im);im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);A=im.getchannel("A")
    rgb=ImageEnhance.Color(ImageEnhance.Contrast(im.convert("RGB")).enhance(1.14)).enhance(1.35);rgb=ImageOps.posterize(rgb.filter(ImageFilter.MedianFilter(3)),5);im=rgb.convert("RGBA");im.putalpha(A)
    p=rim+6;c=Image.new("L",(im.width+2*p,im.height+2*p),0);c.paste(A.point(lambda v:255*(v>90)),(p,p));e=c.filter(ImageFilter.MaxFilter(2*rim+1)).filter(ImageFilter.GaussianBlur(4)).point(lambda v:max(0,min(255,(v-110)*9)))
    s=Image.new("RGBA",c.size,(255,247,226,0));s.putalpha(e);s.alpha_composite(im,(p,p));s.save(O+o+".webp",quality=84);print(o,s.size)
if sys.argv[1]=="delhi":
    landmark("gate-0","gate",(196,30,32),(255,243,214));sticker("golgappa-0","golgappe",620,(0,0,.745,1));sticker("chole-4","chole",700);sticker("rick-6","rickshaw",640)
if sys.argv[1]=="bengaluru":
    landmark("vs-8","soudha",(20,72,50),(255,244,222),18);sticker("dosa-6","dosa",640);sticker("coffee","coffee",560);sticker("auto","auto",680)
if sys.argv[1]=="mumbai":
    landmark("gateway","gateway",(24,70,140),(255,245,224),30);sticker("vadapav","vadapav",680);sticker("cycle","cycle",700)
if sys.argv[1]=="hyderabad":
    landmark("charminar","charminar",(134,60,26),(247,234,204),22);sticker("biryani","biryani",700);sticker("chai","chai",700);sticker("pearls","pearls",620)
