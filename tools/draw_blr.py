# Bengaluru's drawn pieces: trumpet trees over a traffic jam, Church Street bookshop, flower wheels, border. Run from tools/.
import kit
from kit import *
O="../art/bengaluru/";INK="#143c2c";P="#ee7ba0";H="#d63d75";L="#f9c3cf";C="#fff3dc";G="#2f8a57";M="#a9cf9a";D="#1d5a3d"
kit.BK=[P,H,C,G,M,"#f3d9a4",D,L]
S=lambda w,h,s:svg(w,h,s,INK)
open(O+"wheel-a.svg","w").write(S(600,600,wheel(G,[P,C,L,H],12)));open(O+"wheel-b.svg","w").write(S(600,600,wheel(C,[G,M,P,H],18)))
# border: silk-sari temple points with jasmine above
s=r(-5,0,130,64,D)+"".join(p(f"M{x} 64l20 -34 20 34Z",P)+p(f"M{x+9} 64l11 -18 11 18Z",C) for x in(0,40,80))+"".join("".join(c(x+6*math.cos(a*1.2566),14+6*math.sin(a*1.2566),4.6,C,'stroke-width="1.5"') for a in range(5))+c(x,14,3,H,'stroke-width="1.5"') for x in(20,60,100))+"".join(p(f"M{x} 22C{x-7} 16 {x-7} 10 {x} 5C{x+7} 10 {x+7} 16 {x} 22Z",M,'stroke-width="2"') for x in(0,40,80,120))
open(O+"border.svg","w").write(S(120,64,s))
random.seed(5)
def bloom(x,y,q,f):
    t=random.uniform(0,72);return f'<g transform="translate({x:.0f} {y:.0f}) rotate({t:.0f})">'+"".join(f'<ellipse cx="0" cy="{-q*.62:.1f}" rx="{q*.46:.1f}" ry="{q*.6:.1f}" fill="{f}" stroke-width="1.6" transform="rotate({72*i})"/>' for i in range(5))+c(0,0,q*.27,"#f6c945",'stroke-width="1.4"')+"</g>"
def tree(x,y,w,h,base): # w,h: size of the crown; base: ground level
    t=w*.055
    o=p(f"M{x-t*1.5} {base}C{x-t} {base-60} {x-t} {y+h*.7} {x-w*.26} {y+h*.42}M{x+t*1.5} {base}C{x+t} {base-60} {x+t} {y+h*.7} {x+w*.28} {y+h*.4}",e=f'stroke-width="{t*1.3:.0f}"')+p(f"M{x-t*1.6:.0f} {base}C{x-t:.0f} {base-70} {x-t*.8:.0f} {y+h*.8:.0f} {x-t:.0f} {y+h*.4:.0f}H{x+t:.0f}C{x+t*.8:.0f} {y+h*.8:.0f} {x+t:.0f} {base-70} {x+t*1.6:.0f} {base}Z","#8a5a44")
    b=[(x+w*a,y+h*e,w*q) for a,e,q in((-.33,.56,.17),(.33,.55,.17),(-.2,.3,.19),(.2,.29,.19),(0,.18,.17),(0,.5,.22),(-.12,.66,.13),(.14,.66,.13))]
    o+="".join(c(*q,INK,f'stroke-width="7"') for q in b)+"".join(c(*q,P,'stroke="none"') for q in b)
    for a,e,q in b:
        o+=p(f"M{a-q*.5:.0f} {e+q*.55:.0f}q{q*.5:.0f} {q*.28:.0f} {q:.0f} 0",e=f'stroke="{H}" stroke-width="4"')
        for _ in range(int(q/6.5)): u=random.uniform(0,6.28);v=q*.86*random.random()**.5;o+=bloom(a+v*math.cos(u),e+v*math.sin(u),random.uniform(10,15),random.choice([L,H,C,L]))
    return o
W=760
def wheelc(x,y,q): return c(x,y,q,INK)+c(x,y,q*.5,C)+c(x,y,q*.16,INK)
def car(x,y,w,f,g): # seen from the side, facing left
    h=w*.42
    return p(f"M{x} {y}V{y-h*.42:.0f}Q{x+w*.02:.0f} {y-h*.52:.0f} {x+w*.2:.0f} {y-h*.56:.0f}L{x+w*.33:.0f} {y-h*.93:.0f}Q{x+w*.36:.0f} {y-h} {x+w*.45:.0f} {y-h}H{x+w*.72:.0f}Q{x+w*.8:.0f} {y-h} {x+w*.84:.0f} {y-h*.9:.0f}L{x+w*.93:.0f} {y-h*.56:.0f}Q{x+w} {y-h*.5:.0f} {x+w} {y-h*.36:.0f}V{y}Z",f)+p(f"M{x+w*.27:.0f} {y-h*.56:.0f}L{x+w*.37:.0f} {y-h*.86:.0f}H{x+w*.55:.0f}V{y-h*.56:.0f}ZM{x+w*.6:.0f} {y-h*.56:.0f}V{y-h*.86:.0f}H{x+w*.74:.0f}L{x+w*.85:.0f} {y-h*.56:.0f}Z",C)+p(f"M{x} {y-h*.3:.0f}H{x+w}M{x+w*.58:.0f} {y-h*.56:.0f}V{y-4}",e='stroke-width="2"')+c(x+w*.05,y-h*.36,w*.028,"#f6c945",'stroke-width="2"')+"".join(c(x+w*.2+i*w*.11,y-h*.15,w*.022,g,'stroke-width="1.5"') for i in range(6))+wheelc(x+w*.22,y,w*.092)+wheelc(x+w*.78,y,w*.092)
def bus(x,y,w,h):
    o=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="14" fill="{G}"/>'+r(x,y-h*.48,w,h*.12,C)+"".join(p(f"M{x+i*w/14:.1f} {y-h*.36:.0f}l{w/28:.1f} {h*.1:.1f} {w/28:.1f} {-h*.1:.1f}Z",P,'stroke-width="2"') for i in range(14))
    for i in range(5):
        a=x+w*.19+i*w*.155;o+=r(a,y-h*.87,w*.125,h*.31,C);o+=c(a+w*.06,y-h*.66,h*.065,"#8a5a44",'stroke-width="2"')+p(f"M{a+w*.06-h*.1:.0f} {y-h*.56:.0f}q{h*.1:.0f} {-h*.1:.0f} {h*.2:.0f} 0Z",[H,M,P,L,H][i],'stroke-width="2"')
    return o+r(x+w*.03,y-h*.87,w*.12,h*.72,M)+p(f"M{x+w*.09:.0f} {y-h*.87:.0f}V{y-h*.15:.0f}",e='stroke-width="2"')+c(x+w*.96,y-h*.2,6,H,'stroke-width="2"')+wheelc(x+w*.43,y,h*.15)+wheelc(x+w*.78,y,h*.15)
def scooter(x,y,f,g):
    return wheelc(x,y,15)+wheelc(x+74,y,15)+p(f"M{x+2} {y-12}L{x+14} {y-54}L{x+26} {y-54}L{x+24} {y-14}H{x+42}Q{x+44} {y-38} {x+62} {y-38}H{x+88}Q{x+98} {y-20} {x+90} {y-8}H{x+14}Z",f)+p(f"M{x+6} {y-62}L{x+30} {y-54}",e='stroke-width="5"')+p(f"M{x+50} {y-38}Q{x+42} {y-84} {x+60} {y-90}Q{x+80} {y-86} {x+78} {y-38}Z",g)+p(f"M{x+60} {y-80}L{x+26} {y-58}",e=f'stroke="{INK}" stroke-width="9"')+p(f"M{x+60} {y-80}L{x+28} {y-59}",e='stroke="#8a5a44" stroke-width="5"')+c(x+60,y-104,16,H)+p(f"M{x+45} {y-103}h14v12",C,'stroke-width="2"')
s=r(0,330,W,130,C)+"".join(p(f"M{i*38} 332v-10q19 -18 38 0v10Z",[M,L][i%2]) for i in range(20))+p("M0 372H760M0 414H760"+"".join(f"M{i*76+38*(j%2)} {332+j*41}v41" for j in range(3) for i in range(11)),e=f'stroke="{L}" stroke-width="3"')
s=tree(620,0,330,330,440)+tree(390,70,270,270,440)+tree(130,22,330,320,440)+s+r(0,450,W,174,"#7d9a86")+r(0,446,W,16,C)
s+=p("M20 542h60M130 542h60M240 542h60M350 542h60M460 542h60M570 542h60M680 542h60",e=f'stroke="{C}" stroke-width="7"')
s+=bus(330,524,400,176)+car(-60,520,210,L,H)+car(540,600,216,C,G)+scooter(402,608,H,C)+"".join(bloom(random.uniform(10,750),random.choice([470,480,550,612]),9,random.choice([P,L,H])) for _ in range(14))
open(O+"traffic.svg","w").write(S(W,624,s))
# Church Street: a two-floor corner bookshop on cobbles
random.seed(9)
s=r(40,150,480,436,P)+"".join(r(34+i*30.8,134,30.8,20,[C,G][i%2]) for i in range(16))+p("M150 134V92Q150 80 164 80H206Q222 34 280 34T354 80H396Q410 80 410 92V134Z",G)+c(280,86,26,C)+"".join(f'<g transform="rotate({i*60} 280 86)">'+p("M280 86C271 76 273 66 280 62C287 66 289 76 280 86Z",H,'stroke-width="2"')+"</g>" for i in range(6))
def window(x,y,w,h):
    o=p(f"M{x} {y+h}V{y+w*.42}A{w/2} {w*.42} 0 0 1 {x+w} {y+w*.42}V{y+h}Z","#14362a");o+=row(x+5,y+h-52,w-10,48)+r(x+3,y+h-56,w-6,5,C,'stroke-width="2"')+row(x+9,y+h-96,w-18,40);return o+p(f"M{x} {y+h}V{y+w*.42}A{w/2} {w*.42} 0 0 1 {x+w} {y+w*.42}V{y+h}ZM{x+w/2} {y}V{y+h}",e='stroke-width="4"')+r(x-8,y+h,w+16,12,C)+"".join(c(x+4+i*(w-8)/5,y+h-3,10,[M,G][i%2],'stroke-width="2"')+c(x+4+i*(w-8)/5,y+h-9,5,[L,H,C][i%3],'stroke-width="1.5"') for i in range(6))
s+="".join(window(x,172,98,120) for x in(72,231,390))
s+=r(30,318,500,74,C)+r(39,326,482,58,"none",'stroke-width="2"')+f'<g stroke="none" fill="{D}" text-anchor="middle"><text x="280" y="352" font-family="Noto Serif Kannada" font-weight="900" font-size="25">ಪುಸ್ತಕದ ಅಂಗಡಿ</text><text x="280" y="380" font-family="Anton" font-size="13" letter-spacing="6">BOOK SHOP</text></g>'
for i in range(12): x=34+41*i;s+=p(f"M{x} 392h41l0 22q-20.5 22 -41 0Z",[H,C][i%2])
s+=r(54,434,166,152,"#14362a")+r(340,434,166,152,"#14362a")+r(236,434,88,152,G)+r(248,446,64,88,C)+row(252,478,56,52)+c(312,552,5,"#f6c945",'stroke-width="2"')
for x in(58,344):
    for j in range(2): s+=row(x,440+60*j,158,54)+r(x-2,494+60*j,162,6,C,'stroke-width="2"')
s+=pile(66,586,4,78)+pile(398,586,6,82)+pile(350,586,3,60)
s+=p("M14 586V352",e='stroke-width="9"')+p("M14 356Q14 330 -4 330",e='stroke-width="5"')+c(14,338,17,"#f9dc85")+p("M2 322h24l-12 -13Z",G)+r(4,574,20,14,G)
s+=r(0,586,560,26,M)+p("".join(f"M{i*28+14*(j%2)} {586+j*13}v13" for j in range(2) for i in range(21))+"M0 599H560",e='stroke-width="2"')
open(O+"bookshop.svg","w").write(S(560,612,s))
