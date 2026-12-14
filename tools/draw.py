# Delhi's drawn pieces: bookshop, Chandni Chowk street, painted flower wheel, border. Run from tools/.
import kit
from kit import *
O="../art/delhi/";INK="#4a0f12";R="#d3232a";OR="#f0742a";C="#fff1d0";Y="#f7b52c";D="#a3161c";B="#7a3b1c"
open(O+"wheel-a.svg","w").write(svg(600,600,wheel(OR,[R,Y,C,D])));open(O+"wheel-b.svg","w").write(svg(600,600,wheel(C,[OR,C,Y,R],14)))
# border strip, tiles sideways
s=r(-5,0,130,64,R)+p("M0 64C0 22 60 22 60 64M60 64C60 22 120 22 120 64",Y)+p("M14 64C14 38 46 38 46 64M74 64C74 38 106 38 106 64",OR)+c(30,56,6,C)+c(90,56,6,C)+p("M60 34C48 22 52 10 60 5C68 10 72 22 60 34Z",C)+p("M0 34C-12 22 -8 10 0 5C8 10 12 22 0 34ZM120 34C108 22 112 10 120 5C128 10 132 22 120 34Z",C)+c(30,12,5,Y)+c(90,12,5,Y)
open(O+"border.svg","w").write(svg(120,64,s))
random.seed(11);kit.BK=[R,OR,Y,C,"#2f6b5d","#25506e",D,"#e9d3a0"]
s=r(22,96,516,500,B)+r(10,586,540,20,D)
s+=p("M22 96V62Q22 46 40 46H196Q212 8 280 8T364 46H520Q538 46 538 62V96Z",OR)+c(280,52,24,Y)+"".join(f'<g transform="rotate({i*45} 280 52)">'+p("M280 52C272 42 274 34 280 30C286 34 288 42 280 52Z",R,'stroke-width="2"')+"</g>" for i in range(8))
s+=r(34,84,492,92,C)+r(44,94,472,72,"none",'stroke-width="2"')+f'<g stroke="none" fill="{D}" text-anchor="middle"><text x="280" y="127" font-family="Rozha One" font-size="32">किताबों की दुकान</text><text x="280" y="161" font-family="Anton" font-size="15" letter-spacing="7">BOOK SHOP</text></g>'
for i in range(12): x=34+41*i;f=[R,C][i%2];s+=p(f"M{x} 176h41v34q0 18 -20.5 18t-20.5 -18Z",f)
s+=r(40,236,168,250,"#3a1512")+r(352,236,168,250,"#3a1512")+r(220,236,120,350,"#3a1512")
for x in(44,356):
    for j in range(4): s+=row(x,240+60*j,160,56)+r(x-2,296+60*j,164,6,Y,'stroke-width="2"')
for j in range(4): s+=row(226,252+54*j,108,48)+r(224,300+54*j,112,5,Y,'stroke-width="2"')
s+=c(280,262,13,Y)+p("M280 236v14")+p("M40 486h168v100H40ZM352 486h168v100H352Z",OR)+r(54,500,140,72,R)+r(366,500,140,72,R)+p("M124 506l48 30-48 30-48-30ZM436 506l48 30-48 30-48-30Z",Y)
s+=pile(44,586,8,74)+pile(128,586,5,80)+pile(446,586,10,72)+pile(362,586,4,78)+pile(236,586,6,88)
open("../art/delhi/bookshop.svg","w").write(svg(560,612,s))
# Chandni Chowk: old house fronts, balconies, a dome, wires, shop awnings
W=760;s=c(560,150,74,Y)
def dome(x,y,q): return p(f"M{x-q} {y}C{x-q*1.35} {y-q} {x-q*.3} {y-q*1.3} {x} {y-q*1.85}C{x+q*.3} {y-q*1.3} {x+q*1.35} {y-q} {x+q} {y}Z",C)+p(f"M{x} {y}V{y-q*1.75}M{x-q*.5} {y}C{x-q*.7} {y-q} {x-q*.2} {y-q*1.2} {x} {y-q*1.8}M{x+q*.5} {y}C{x+q*.7} {y-q} {x+q*.2} {y-q*1.2} {x} {y-q*1.8}",e=f'stroke="{R}" stroke-width="4"')+p(f"M{x} {y-q*1.85}v-24")+c(x,y-q*1.85-26,5,Y)
def tower(x,y): return r(x-15,y,30,400,C)+"".join(r(x-15,y+30*i,30,14,R,'stroke-width="2"') for i in range(1,11))+r(x-23,y-8,46,12,OR)+r(x-13,y-36,26,28,C)+dome(x,y-36,15)
s+=tower(336,130)+tower(640,130)+r(370,212,236,300,OR)+dome(424,212,36)+dome(552,212,36)+dome(488,200,54)
def arch(x,y,w,h,f,g): return p(f"M{x} {y+h}V{y+w*.5}Q{x} {y+w*.22} {x+w*.22} {y+w*.2}Q{x+w*.36} {y+w*.16} {x+w/2} {y}Q{x+w*.64} {y+w*.16} {x+w*.78} {y+w*.2}Q{x+w} {y+w*.22} {x+w} {y+w*.5}V{y+h}Z",f)+(p(f"M{x+w/2} {y+8}V{y+h}M{x} {y+h*.6}h{w}",e='stroke-width="2"')+c(x+w/2,y+w*.34,4,g,'stroke-width="2"'))
def house(x,y,w,f,g,win,n):
    o=r(x,y,w,620-y,f)+r(x-6,y-12,w+12,16,g)+"".join(c(x+8+i*(w-16)/(w//20),y-18,6,g,'stroke-width="2"') for i in range(w//20+1));k=(w-24)/n;t=y+26
    while t<430:
        for i in range(n): o+=arch(x+14+i*k,t,k-8,74,win,Y)
        o+=r(x+4,t+80,w-8,10,g)+p("".join(f"M{x+10+j*12} {t+62}v18" for j in range(int((w-16)/12)+1))+f"M{x+6} {t+62}h{w-12}",e='stroke-width="2.5"');t+=108
    return o
s+=house(14,182,168,R,Y,C,3)+house(182,262,160,C,OR,OR,3)+house(342,322,190,Y,R,R,4)+house(532,232,214,OR,C,D,4)
for x,w,f in((14,168,Y),(182,160,R),(342,190,C),(532,214,R)):
    s+=r(x+6,512,w-12,108,"#3a1512");q=w/8
    for i in range(8): s+=p(f"M{x+i*q:.1f} 490h{q:.1f}v26q0 12 {-q/2:.1f} 12t{-q/2:.1f} -12Z",[f,C if f!=C else OR][i%2])
    s+="".join(c(x+20+i*(w-40)/6,586-(i%2)*10,12,[OR,Y,R,C][i%4],'stroke-width="2"') for i in range(7))+r(x+4,596,w-8,26,f)
s+=p("M0 236Q180 300 340 270T760 214M0 262Q240 330 420 290T760 250M0 222Q300 340 760 280",e='stroke-width="2.5"')
open(O+"chowk.svg","w").write(svg(W,624,s))
