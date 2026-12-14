# Hyderabad's drawn pieces: Laad Bazaar bangle shop, Tollywood hoarding in the old city, star patterns, border. Run from tools/.
from kit import *
O="../art/hyderabad/";INK="#3d2815";Y="#dfb65a";M="#c48a25";OR="#c4652f";R="#96401f";C="#f5e6c2";F="#ead09a";SK="#b9794c";GR="#7d8250"
S=lambda w,h,s:svg(w,h,s,INK)
def star(x,y,k,a,b,f,off=0,e=""): return p("M"+"L".join(f"{x+(a if i%2==0 else b)*math.sin(math.pi*i/k+off):.1f} {y-(a if i%2==0 else b)*math.cos(math.pi*i/k+off):.1f}" for i in range(2*k))+"Z",f,e)
def jaali(bg,q): # stone-screen rosette built from stars
    s=c(300,300,292,bg)+c(300,300,272,q[0])+star(300,300,16,268,214,q[1])+star(300,300,16,224,178,q[2],math.pi/16)
    for i in range(16): a=math.tau*(i+.5)/16;s+=star(300+232*math.sin(a),300-232*math.cos(a),4,15,6,q[3],a,'stroke-width="2"')
    s+=c(300,300,168,q[3])+star(300,300,8,164,108,q[0])+star(300,300,8,164,108,"none",math.pi/8)
    for i in range(8): a=math.tau*i/8;s+=star(300+112*math.sin(a),300-112*math.cos(a),6,17,9,q[1],a,'stroke-width="2"')
    return s+c(300,300,78,q[2])+star(300,300,8,74,46,q[3])+star(300,300,8,44,24,q[0],math.pi/8)+c(300,300,12,q[2])
open(O+"wheel-a.svg","w").write(S(600,600,jaali(OR,[C,Y,R,F])));open(O+"wheel-b.svg","w").write(S(600,600,jaali(C,[M,C,OR,Y])))
def cusp(x,y,w,h,f,e=""): # scalloped Deccan arch, y is its tip
    q=w/10;return p(f"M{x} {y+h}V{y+w*.55:.1f}q{-.1*q:.1f} {-1.7*q:.1f} {1.2*q:.1f} {-2*q:.1f}q{.1*q:.1f} {-1.5*q:.1f} {1.6*q:.1f} {-1.6*q:.1f}q{.5*q:.1f} {-1.2*q:.1f} {2.2*q:.1f} {-1.9*q:.1f}q{1.7*q:.1f} {.7*q:.1f} {2.2*q:.1f} {1.9*q:.1f}q{1.5*q:.1f} {.1*q:.1f} {1.6*q:.1f} {1.6*q:.1f}q{1.3*q:.1f} {.3*q:.1f} {1.2*q:.1f} {2*q:.1f}V{y+h}Z",f,e)
# border: arches with a pearl string looped above
s=r(-5,0,130,64,R)+"".join(cusp(x+3,22,54,48,Y)+cusp(x+14,33,32,40,OR)+c(x+30,55,5,C,'stroke-width="2"') for x in(0,60))+r(-5,0,130,8,M)
s+="".join(c(x+30+28*math.sin(t),8+9*math.cos(t)*1.1,3.8,C,'stroke-width="1.4"') for x in(0,60) for t in(-1.5,-1,-.5,0,.5,1,1.5))
open(O+"border.svg","w").write(S(120,64,s))
random.seed(21);BG=[OR,R,Y,M,"#8c2f3a",GR,"#4f7068","#c98a7a",C]
def bangles(x,y,w,h): # stacks of bangles threaded on an upright rod
    o="";n=round(w/24)
    for i in range(n):
        f=random.choice(BG);g=random.choice([C,Y]);X=x+(i+.5)*w/n;k=round(h*random.uniform(.6,.92)/6)
        for j in range(k): o+=f'<ellipse cx="{X:.1f}" cy="{y+h-4-j*6:.1f}" rx="{w/n*.45:.1f}" ry="4.6" fill="{g if j%4==2 else f}" stroke-width="1.5"/>'
        o+=f'<ellipse cx="{X:.1f}" cy="{y+h-4-k*6+5:.1f}" rx="{w/n*.25:.1f}" ry="2" fill="{INK}" stroke="none"/>'
    return o
def peel(x,y,k,f): return p("M"+"L".join(f"{x+k*random.uniform(.6,1.1)*math.cos(t/9*math.tau):.0f} {y+k*.6*random.uniform(.6,1.1)*math.sin(t/9*math.tau):.0f}" for t in range(9))+"Z",f,'stroke="none" opacity=".55"')
def strand(x,y,n): return "".join(c(x,y+i*9,4.2,C,'stroke-width="1.5"') for i in range(n))+c(x,y+n*9+3,6,OR,'stroke-width="1.5"')
# the bangle shop
s=r(34,120,492,466,Y)+"".join(peel(random.uniform(60,500),random.uniform(150,235),random.uniform(14,30),C) for _ in range(9))
s+=r(22,104,516,20,OR)+"".join(cusp(26+i*36.3,70,36.3,34,[C,Y][i%2]) for i in range(14))
for x in(34,526): s+=r(x-17,56,34,530,F)+"".join(r(x-17,y,34,8,OR,'stroke-width="2"') for y in(120,230,330,440))+r(x-22,48,44,12,OR)+p(f"M{x-17} 48C{x-28} 24 {x-6} 14 {x} -2C{x+6} 14 {x+28} 24 {x+17} 48Z",C)+c(x,-4,5,M)
s+="".join(cusp(x,140,78,92,R)+cusp(x+9,154,60,78,F)+p("".join(f"M{x+9+j*15} 176v56" for j in range(1,4))+f"M{x+9} 194h60M{x+9} 213h60",e='stroke-width="3"')+r(x-6,230,90,9,OR) for x in(84,184,298,398))
s+=r(52,254,456,72,R)+r(61,262,438,56,C)+f'<g stroke="none" fill="{R}" text-anchor="middle"><text x="280" y="289" font-family="Noto Serif Telugu" font-weight="900" font-size="23">గాజుల దుకాణం</text><text x="280" y="314" font-family="Anton" font-size="12" letter-spacing="6">BANGLE SHOP</text></g>'
s+=cusp(56,334,140,252,"#2e1c0e")+cusp(210,334,140,252,"#2e1c0e")+cusp(364,334,140,252,"#2e1c0e")
for x in(58,212,366): s+="".join(strand(x+16+i*21.2,390+abs(i-2.5)*9-12,3 if x!=212 else 6) for i in range(6))
for x in(58,366):
    for y in(430,484,538): s+=bangles(x+4,y,128,44)+r(x-2,y+44,140,7,M,'stroke-width="2"')
s+="".join(c(x,y,q,"none",f'stroke="{INK}" stroke-width="11"')+c(x,y,q,"none",f'stroke="{f}" stroke-width="6.5"')+c(x,y,q,"none",f'stroke="{C}" stroke-width="2.5" stroke-dasharray="1 8"') for x,y,q,f in((250,498,22,OR),(300,492,26,"#8c2f3a"),(274,516,20,GR)))
s+=r(214,534,132,52,OR)+"".join(star(236+i*29,560,8,12,7,Y,0,'stroke-width="2"') for i in range(4))+r(10,586,540,24,F)+p("M10 598H550M80 586v12M190 586v12M300 586v12M410 586v12M500 586v12M130 598v12M250 598v12M360 598v12M460 598v12",e='stroke-width="2"')
open(O+"bookshop.svg","w").write(S(560,612,s))
# the hoarding, over old-city roofs
random.seed(4);W=760
s="".join(p(f"M{x} 600V60M{x+9} 600V60",e=f'stroke="{INK}" stroke-width="12"')+p(f"M{x+4} 600V60",e=f'stroke="{M}" stroke-width="13"') for x in(150,400,660))
s+=r(96,36,620,372,R)+r(108,48,596,348,F)+'<defs><clipPath id="po"><rect x="109" y="49" width="594" height="346"/></clipPath></defs><g clip-path="url(#po)">'
s+="".join(p(f"M480 230L{480+640*math.cos(a):.0f} {230+640*math.sin(a):.0f}L{480+640*math.cos(a+.131):.0f} {230+640*math.sin(a+.131):.0f}Z",[Y,OR][i%2],'stroke="none"') for i,a in enumerate(math.tau*k/24 for k in range(24)))
s+=star(480,206,20,172,150,R)+star(480,206,20,152,132,C,.1)
X=480
def limb(d,f,w): return p(d,e=f'stroke-width="{w+6}"')+p(d,e=f'stroke="{f}" stroke-width="{w}"')
# raised arm, behind the head
s+=limb(f"M{X+78} 352L{X+148} 236",SK,40)+limb(f"M{X+148} 236L{X+78} 110",SK,27)+limb(f"M{X+74} 360L{X+104} 312",R,50)
s+="".join(p(f"M{X+148-70*t-17:.0f} {236-126*t+10:.0f}L{X+148-70*t+17:.0f} {236-126*t-10:.0f}",e=f'stroke="{INK}" stroke-width="11"')+p(f"M{X+148-70*t-16:.0f} {236-126*t+9:.0f}L{X+148-70*t+16:.0f} {236-126*t-9:.0f}",e=f'stroke="{f}" stroke-width="6.5"') for t,f in((.4,M),(.5,C),(.6,"#8c2f3a"),(.7,Y),(.8,OR)))
s+="".join(p(f"M{X+78} 106L{a} {b}",e='stroke-width="15"') for a,b in((X+34,86),(X+42,70),(X+58,60),(X+80,62)))+c(X+74,102,16,SK)+"".join(p(f"M{X+78} 106L{a} {b}",e=f'stroke="{SK}" stroke-width="9.5"') for a,b in((X+34,86),(X+42,70),(X+58,60),(X+80,62)))
# braid with jasmine, body, face
s+=p(f"M{X-40} 150C{X-84} 190 {X-64} 250 {X-82} 300C{X-92} 340 {X-74} 372 {X-84} 410H{X-40}C{X-46} 360 {X-38} 320 {X-36} 280Z",INK)+"".join(c(X-66-10*math.sin(i*.7),206+i*17,9,C,'stroke-width="2"')+c(X-50-8*math.sin(i*.7),212+i*17,8,C,'stroke-width="2"') for i in range(11))
s+=p(f"M{X-118} 410C{X-112} 330 {X-64} 318 {X-24} 300H{X+24}C{X+66} 318 {X+104} 330 {X+112} 410Z",R)+p(f"M{X-40} 306Q{X} 362 {X+40} 306L{X+24} 296H{X-24}Z",SK)
s+=p(f"M{X-118} 410C{X-114} 350 {X-92} 326 {X-58} 316C{X-10} 346 {X+38} 374 {X+60} 410Z",Y)+p(f"M{X-58} 316C{X-10} 346 {X+38} 374 {X+60} 410",e=f'stroke="{OR}" stroke-width="10"')
s+=p(f"M{X-20} 262V304Q{X} 320 {X+20} 304V262Z","#a56a40")+"".join(c(X+a,300+18*math.cos(a/20)-2,5,C,'stroke-width="1.6"') for a in range(-30,31,10))
s+=p(f"M{X-58} 190C{X-70} 120 {X-36} 92 {X} 90C{X+36} 92 {X+70} 120 {X+58} 190C{X+62} 214 {X+52} 232 {X+46} 238H{X-46}C{X-52} 232 {X-62} 214 {X-58} 190Z",INK)
s+=p(f"M{X-46} 176C{X-50} 226 {X-32} 266 {X-8} 278Q{X} 281 {X+8} 278C{X+32} 266 {X+50} 226 {X+46} 176C{X+40} 142 {X+14} 130 {X} 116C{X-14} 130 {X-40} 142 {X-46} 176Z",SK)
s+=p(f"M{X} 94V140",e=f'stroke="{Y}" stroke-width="4"')+c(X,146,9,M,'stroke-width="2"')+c(X,146,3.5,C,'stroke="none"')+c(X,170,5.5,"#8c2f3a",'stroke="none"')
for d in(-1,1):
    e=X+d*22;s+=p(f"M{e-16} 198Q{e} 182 {e+16} 198Q{e} 208 {e-16} 198Z",C,'stroke-width="3.5"')+c(e,196,6.4,INK,'stroke="none"')+c(e+2,194,2,C,'stroke="none"')+p(f"M{e+d*16} 198l{d*8} -6",e='stroke-width="4"')+p(f"M{e-d*14} 180Q{e+d*2} 168 {e+d*18} 178",e='stroke-width="4.5"')
    s+=c(X+d*50,226,7,Y,'stroke-width="2"')+p(f"M{X+d*50-13} 252Q{X+d*50-12} 232 {X+d*50} 232Q{X+d*50+12} 232 {X+d*50+13} 252Z",M)+"".join(c(X+d*50+k,257,3.6,C,'stroke-width="1.5"') for k in(-9,0,9))
s+=p(f"M{X+2} 200Q{X+8} 222 {X} 226Q{X-5} 227 {X-8} 223",e='stroke-width="2.5"')+c(X+10,222,3.2,Y,'stroke-width="1.5"')+p(f"M{X-17} 244Q{X-7} 236 {X} 241Q{X+7} 236 {X+17} 244Q{X} 262 {X-17} 244Z","#8c2f3a",'stroke-width="2.5"')+p(f"M{X-15} 245Q{X} 250 {X+15} 245",e='stroke-width="2"')
# title, stars, paper wear
s+=p("M109 250L342 214V318L109 352Z",R)+f'<g transform="rotate(-8.5 224 290)" text-anchor="middle" stroke="none" fill="{C}"><text x="222" y="304" font-family="Noto Serif Telugu" font-weight="900" font-size="50">సినిమా</text></g>'
s+=star(172,120,5,36,15,C)+star(252,92,5,22,9,R)+star(248,168,5,18,8,C)+star(664,356,5,24,10,C)+"</g>"
s+=p("M108 396V352L128 366L132 384L160 396ZM704 48V84L688 74L678 58L656 48Z","#b98f55")+p("M300 48v30M300 210v20M300 330v66",e='stroke-width="1.6" opacity=".5"')
s+="".join(c(106+i*27.6,36,6,[Y,C][i%2],'stroke-width="2"') for i in range(23))
def dome(x,y,q,f): return p(f"M{x-q} {y}C{x-q*1.4} {y-q} {x-q*.3} {y-q*1.25} {x} {y-q*1.8}C{x+q*.3} {y-q*1.25} {x+q*1.4} {y-q} {x+q} {y}Z",f)+p(f"M{x} {y-q*1.8}v-14",e='stroke-width="4"')+c(x,y-q*1.8-16,4,M)
for x,w,y,f in((6,190,452,Y),(196,180,482,C),(376,200,456,OR),(576,180,478,F)):
    s+="".join(cusp(x+i*w/6,y-20,w/6,20,[C,Y][i%2]) for i in range(6))+r(x,y,w,624-y,f)+"".join(peel(random.uniform(x+24,x+w-24),random.uniform(y+14,602),random.uniform(9,18),[C,M,Y,C][i%4]) for i in range(4))
    n=3
    for i in range(n): a=x+12+i*(w-16)/n;k=(w-16)/n-8;s+=cusp(a,y+16,k,596-y-10,R if f!=OR else INK)+cusp(a+6,y+28,k-12,596-y-28,"#2e1c0e")+p(f"M{a} {y+84}h{k}"+"".join(f"M{a+j*k/5:.0f} {y+84}v26" for j in range(6))+f"M{a} {y+110}h{k}",e=f'stroke="{M}" stroke-width="4"')
s+=dome(24,430,20,C)+dome(738,456,20,C)+r(0,600,W,24,F)+p("M0 428Q190 470 380 440T760 452M0 440Q240 500 480 452T760 470",e='stroke-width="2.5"')
open(O+"hoarding.svg","w").write(S(W,624,s))
