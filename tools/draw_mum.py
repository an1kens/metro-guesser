# Mumbai's drawn pieces: cinema with a made-up star, sea link over Juhu beach, film reel, wheels, border. Run from tools/.
import kit
from kit import *
O="../art/mumbai/";INK="#12294f";B="#2262b3";L="#a6d8ec";G="#3fa796";C="#fff4dc";D="#174a8c";T="#1f7d70";Y="#f4d58a";SK="#c88a5c"
S=lambda w,h,s:svg(w,h,s,INK)
open(O+"wheel-a.svg","w").write(S(600,600,wheel(B,[L,C,G,D],16)));open(O+"wheel-b.svg","w").write(S(600,600,wheel(C,[G,L,B,T],12)))
# border: sea waves under a run of film holes
s=r(-5,0,130,64,B)+r(-5,0,130,20,INK)+"".join(f'<rect x="{x}" y="5" width="13" height="10" rx="2" fill="{C}" stroke="none"/>' for x in range(5,120,24))
for y,o in((46,0),(62,20),(78,0)):
    for x in range(-40+o,160,40): s+=c(x,y,20,G if y!=62 else L)+c(x,y,12.5,C,'stroke-width="2"')+c(x,y,5.5,B,'stroke-width="2"')
open(O+"border.svg","w").write(S(120,64,s))
# film reel with its strip unrolling
s=p("M300 520C440 560 520 470 610 520S700 600 690 640",e='stroke-width="84"')+p("M300 520C440 560 520 470 610 520S700 600 690 640",e=f'stroke="{D}" stroke-width="77"')+p("M300 520C440 560 520 470 610 520S700 600 690 640",e=f'stroke="{L}" stroke-width="44" stroke-dasharray="42 9" stroke-linecap="butt"')
s+="".join(p("M300 520C440 560 520 470 610 520S700 600 690 640",e=f'stroke="{C}" stroke-width="68" stroke-dasharray="7 12" stroke-linecap="butt"').replace('stroke-width="68"','stroke-width="68" mask="url(#m)"') for _ in [0])
s='<defs><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="760" height="700"><rect width="760" height="700" fill="#fff" stroke="none"/><path d="M300 520C440 560 520 470 610 520S700 600 690 640" fill="none" stroke="#000" stroke-width="52"/></mask></defs>'+s
s+=c(300,300,262,INK)+c(300,300,252,G)+c(300,300,232,L)+c(300,300,212,G)
for i in range(5):
    a=math.radians(72*i-90);x,y=300+128*math.cos(a),300+128*math.sin(a);s+=c(x,y,62,C)+c(x,y,50,D)+"".join(c(x,y,q,"none",f'stroke="{B}" stroke-width="3"') for q in(40,30,20))
for i in range(5):
    a=math.radians(72*i-54);s+=c(300+176*math.cos(a),300+176*math.sin(a),11,Y)
s+=c(300,300,46,C)+c(300,300,30,B)+c(300,300,11,C)+"".join(c(300+38*math.cos(i*math.pi/4),300+38*math.sin(i*math.pi/4),3.5,INK,'stroke="none"') for i in range(8))
open(O+"reel.svg","w").write(S(740,680,s))
# the cinema
random.seed(3)
def limb(d,f,w=44): return p(d,e=f'stroke-width="{w+6}"')+p(d,e=f'stroke="{f}" stroke-width="{w}"')
s=p("M40 586V250H74V150H104V92H456V150H486V250H520V586Z",L)+"".join(p(f"M{x} 586V{y}",e=f'stroke="{B}" stroke-width="4"') for x,y in((52,262),(64,262),(84,162),(94,162),(466,162),(476,162),(496,262),(508,262)))
s+=r(256,14,48,90,G)+"".join(p(f"M{x} 22V100",e='stroke-width="2"') for x in(268,280,292))+p("M280 14V-4",e='stroke-width="5"')
s+=r(84,58,392,276,INK)+r(92,66,376,260,C)+'<defs><clipPath id="h"><rect x="94" y="0" width="372" height="324"/></clipPath><clipPath id="i"><rect x="94" y="68" width="372" height="256"/></clipPath></defs><g clip-path="url(#i)">'
s+="".join(p(f"M280 200L{280+420*math.cos(a):.0f} {200+420*math.sin(a):.0f}L{280+420*math.cos(a+.13):.0f} {200+420*math.sin(a+.13):.0f}Z",[G,L][i%2],'stroke="none"') for i,a in enumerate(math.tau*k/24 for k in range(24)))
s+=c(280,178,118,Y)+c(280,178,104,C)
s+=p("M70 120L210 60",e=f'stroke-width="52"')+p("M70 120L210 60",e=f'stroke="{L}" stroke-width="30" stroke-dasharray="26 7" stroke-linecap="butt"')+"</g>"
s+='<g clip-path="url(#h)">'
s+=limb("M198 284C168 296 146 312 128 346",T)                                   # arm to the hip
s+=limb("M352 276C392 262 408 224 414 170",T)+limb("M414 152L416 128",SK,26)      # raised arm
s+=r(396,140,38,20,C,'rx="5"')+"".join(p(f"M{x0} 98L{x1} {y1}",e='stroke-width="17"') for x0,x1,y1 in((402,390,60),(411,408,46),(421,428,48),(430,446,64)))+p("M402 118L380 102",e='stroke-width="17"')+c(416,110,23,SK)+"".join(p(f"M{x0} 100L{x1} {y1}",e=f'stroke="{SK}" stroke-width="11.5"') for x0,x1,y1 in((402,390,60),(411,408,46),(421,428,48),(430,446,64)))+p("M404 118L380 102",e=f'stroke="{SK}" stroke-width="11.5"')+p("M404 112Q416 104 430 110",e='stroke-width="2"')
s+=p("M176 340C176 268 206 250 254 236H306C354 250 384 268 384 340Z",T)
s+=p("M250 236L280 326L310 236Z",SK)+p("M264 262Q280 296 296 262",e=f'stroke="{Y}" stroke-width="4"')+c(280,284,6,Y,'stroke-width="2"')
s+=p("M254 232L212 256L238 270L228 282L276 340L262 290Z",G)+p("M306 232L348 256L322 270L332 282L284 340L298 290Z",G)
s+=p("M256 200V238Q280 262 304 238V200Z","#b4774b")+p("M250 226L230 250L262 274L272 248ZM310 226L330 250L298 274L288 248Z",C)
s+=c(236,152,11,SK)+c(324,152,11,SK)+p("M238 128C234 176 246 206 268 218Q280 223 292 218C314 206 326 176 322 128C318 92 242 92 238 128Z",SK)
s+=p("M236 160C224 120 224 84 254 70C276 40 344 40 344 84C350 104 334 130 326 160L321 128C312 110 292 118 270 106C256 102 244 116 239 130Z",INK)+p("M262 82C284 62 312 60 326 78M256 96C282 78 312 80 330 96",e=f'stroke="{B}" stroke-width="4"')
s+=p("M244 138Q260 132 276 138Q278 166 260 170Q244 168 244 138ZM284 138Q300 132 316 138Q316 168 300 170Q282 166 284 138Z",D)+p("M276 141Q280 137 284 141M244 140L237 146M316 140L323 146",e='stroke-width="4"')+p("M251 146l7 -5M292 146l7 -5M252 155l12 -10M293 155l12 -10",e=f'stroke="{L}" stroke-width="3"')
s+=p("M280 164Q272 184 282 186",e='stroke-width="2.5"')+p("M260 196Q272 186 280 191Q288 186 300 196Q288 197 280 195Q272 197 260 196Z",INK)+p("M266 203Q282 212 296 200",e='stroke-width="3"')+p("M272 214h14",e='stroke-width="2"')+"</g>"
s+=p("M20 340Q20 328 32 328H528Q540 328 540 340V398Q540 410 528 410H32Q20 410 20 398Z",B)+r(40,344,480,50,C,'rx="6"')+"".join(c(x,336,4,Y,'stroke-width="1.5"')+c(x,402,4,Y,'stroke-width="1.5"') for x in range(36,536,18))
s+=f'<g stroke="none" fill="{D}" text-anchor="middle"><text x="196" y="381" font-family="Rozha One" font-size="38">सिनेमा</text><text x="364" y="382" font-family="Anton" font-size="34" letter-spacing="4">CINEMA</text></g>'
s+=r(40,410,480,176,D)
def case(x,i):
    o=r(x,428,92,128,Y)+r(x+8,436,76,112,[G,C,L][i%3]);m=x+46
    if i==0: o+=p(f"M{m} 520C{m-44} 490 {m-26} 454 {m} 476C{m+26} 454 {m+44} 490 {m} 520Z",B)
    else: o+=p("M"+"L".join(f"{m+(30 if k%2==0 else 13)*math.sin(k*math.pi/5):.1f} {490-(30 if k%2==0 else 13)*math.cos(k*math.pi/5):.1f}" for k in range(10))+"Z",G)
    return o+p(f"M{x+20} 536h52",e='stroke-width="4"')
s+=case(54,0)+case(414,1)+r(162,428,108,158,T)+r(290,428,108,158,T)+"".join(r(x,440,40,100,L,'rx="18"')+p(f"M{x+8} 470l20 -20M{x+8} 490l26 -26",e=f'stroke="{C}" stroke-width="4"') for x in(170,222,298,350))+p("M216 428V586M344 428V586")+"".join(c(x,552,4,Y,'stroke-width="2"') for x in(209,223,337,351))
s+=r(24,586,512,12,C)+r(8,598,544,14,L)
open(O+"bookshop.svg","w").write(S(560,612,s))
# Bandra-Worli Sea Link behind Juhu beach
random.seed(8);W=760
def pylon(x,y,h,w,sp): # deck height y; a cable-stayed tower like a narrow A
    o=p(f"M{x} {y-h}L{x-sp} {y}H{x+sp}Z",L,'stroke="none"')
    for i in range(1,9): q=sp*i/8;o+=p(f"M{x} {y-h*(.45+.5*i/8):.0f}L{x-q:.0f} {y}M{x} {y-h*(.45+.5*i/8):.0f}L{x+q:.0f} {y}",e=f'stroke="{B}" stroke-width="2.2"')
    return o+p(f"M{x-w} {y+74}L{x-7} {y-h}H{x+7}L{x+w} {y+74}H{x+w-15}L{x+3} {y-h+70}H{x-3}L{x-w+15} {y+74}Z",C)+r(x-w*.62,y-30,w*1.24,9,C)
s=pylon(250,300,252,44,200)+pylon(520,300,252,44,200)
s+=r(-5,368,W+10,130,B)+"".join(r(x,308,14,66,C) for x in range(30,760,60))+r(-5,296,W+10,18,C)+p("M-5 290H765",e='stroke-width="4"')+"".join(p(f"M{x} 296v-16",e='stroke-width="2"') for x in range(10,760,30))

for j in range(4):
    for i in range(-1,14): x=i*60+30*(j%2);y=392+j*26;s+=p(f"M{x} {y+16}A30 24 0 0 1 {x+60} {y+16}Z",[G,L,B,G][j])+p(f"M{x+14} {y+16}A16 13 0 0 1 {x+46} {y+16}Z",C,'stroke-width="2"')
def boat(x,y,f): return p(f"M{x-34} {y}H{x+36}Q{x+28} {y+20} {x+14} {y+20}H{x-18}Q{x-30} {y+18} {x-34} {y}Z",f)+p(f"M{x} {y}V{y-58}",e='stroke-width="4"')+p(f"M{x+5} {y-56}Q{x+40} {y-28} {x+34} {y-8}H{x+5}Z",C)+p(f"M{x-5} {y-46}L{x-26} {y-8}H{x-5}Z",L)
s+=boat(600,398,D)+boat(118,404,G)
s+=p("M-5 486Q60 466 130 484T270 484T410 482T550 486T690 480T770 486V630H-5Z",C)+p("M-5 500Q60 482 130 498T270 498T410 496T550 500T690 494T770 500",e=f'stroke="{L}" stroke-width="7"')+"".join(c(random.uniform(0,760),random.uniform(520,615),2,Y,'stroke="none"') for _ in range(70))
def palm(x,y,h,k):
    o=p(f"M{x-9} {y}Q{x+k*18-6} {y-h*.5} {x+k*34-5} {y-h}H{x+k*34+6}Q{x+k*18+8} {y-h*.5} {x+10} {y}Z","#9a6b48")+"".join(p(f"M{x+k*34*(i/8)**.8-7:.0f} {y-h*i/8:.0f}q7 5 14 0",e='stroke-width="2"') for i in range(1,8));X,Z=x+k*34,y-h
    for a,q in((-175,104),(-5,104),(-150,96),(-30,96),(-205,84),(25,84),(-105,72),(-75,72)):
        t=math.radians(a);ex,ey=X+q*math.cos(t),Z+q*math.sin(t)*.7+q*.34;mx,my=X+q*.55*math.cos(t),Z+q*.62*math.sin(t)-q*.22
        o+=p(f"M{X} {Z}Q{mx:.0f} {my-12:.0f} {ex:.0f} {ey:.0f}Q{mx:.0f} {my+20:.0f} {X} {Z}Z",[G,T][abs(a)%2])+p(f"M{X} {Z}Q{mx:.0f} {my+4:.0f} {ex:.0f} {ey:.0f}",e='stroke-width="1.8"')
    return o+c(X-7,Z+6,8,"#8a5a3c")+c(X+7,Z+8,8,"#8a5a3c")
s+=palm(700,600,330,-1)+palm(744,610,250,-1)+palm(34,560,290,1)
def brolly(x,y,q,a,f,g):
    o=f'<g transform="translate({x} {y}) rotate({a})">'+p(f"M0 0V{-q*1.35:.0f}",e='stroke-width="6"')+p(f"M{-q} {-q*1.1:.0f}A{q} {q*.85:.0f} 0 0 1 {q} {-q*1.1:.0f}Z",f)
    return o+p(f"M{-q*.5:.0f} {-q*1.1:.0f}Q{-q*.42:.0f} {-q*1.75:.0f} 0 {-q*1.95:.0f}Q{q*.42:.0f} {-q*1.75:.0f} {q*.5:.0f} {-q*1.1:.0f}Z",g)+c(0,-q*1.97,5,Y)+"</g>"
s+=brolly(560,590,78,9,B,C)+brolly(438,566,52,-8,G,C)
s+=p("M590 596l70 -10 24 14 -74 12Z",L)+p("M606 594l22 14M630 590l22 14",e=f'stroke="{B}" stroke-width="5"')+c(505,596,17,C)+p("M505 579q-12 17 0 34M505 579q12 17 0 34",B,'stroke-width="2"')
s+="".join(p(f"M{x} {y}q10 -12 20 0q10 -12 20 0",e='stroke-width="4"') for x,y in((372,110),(330,160),(410,70)))
open(O+"seaside.svg","w").write(S(W,624,s))
