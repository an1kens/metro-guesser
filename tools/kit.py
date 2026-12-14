# Shared drawing pieces for every city.
import math,random
BK=[]
svg=lambda w,h,s,ink="#4a0f12":f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><g stroke="{ink}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{s}</g></svg>'
r=lambda x,y,w,h,f,e="":f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {e}/>'
c=lambda x,y,q,f,e="":f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{f}" {e}/>'
p=lambda d,f="none",e="":f'<path d="{d}" fill="{f}" {e}/>'
def wheel(bg,pal,n=16):
    s=c(300,300,292,bg)
    def ring(k,r0,r1,w,f,off=0,inner=None):
        o=""
        for i in range(k):
            t=360/k*(i+off);o+=f'<g transform="rotate({t:.2f} 300 300)">'+p(f"M300 {300-r0}C{300-w} {300-(r0*.55+r1*.45):.0f} {300-w*.8:.0f} {300-r1*.94:.0f} 300 {300-r1}C{300+w*.8:.0f} {300-r1*.94:.0f} {300+w} {300-(r0*.55+r1*.45):.0f} 300 {300-r0}Z",f)+(p(f"M300 {300-r0-10}C{300-w*.4:.0f} {300-(r0+r1)/2:.0f} {300-w*.3:.0f} {300-r1*.88:.0f} 300 {300-r1*.86:.0f}C{300+w*.3:.0f} {300-r1*.88:.0f} {300+w*.4:.0f} {300-(r0+r1)/2:.0f} 300 {300-r0-10}Z",inner) if inner else "")+"</g>"
        return o
    s+="".join(c(300+276*math.cos(2*math.pi*i/48),300+276*math.sin(2*math.pi*i/48),7,pal[2],'stroke-width="2"') for i in range(48))
    s+=ring(n,150,258,36,pal[0],0,pal[1])+ring(n,150,222,22,pal[2],.5)+c(300,300,160,pal[3])+"".join(c(300+146*math.cos(2*math.pi*i/32),300+146*math.sin(2*math.pi*i/32),5,pal[1],'stroke-width="2"') for i in range(32))
    return s+ring(12,60,132,24,pal[1],0,pal[0])+ring(12,60,104,14,pal[2],.5)+c(300,300,64,pal[0])+ring(8,14,56,15,pal[2])+c(300,300,15,pal[3])
def row(x,y,w,h):
    o="";q=x
    while q<x+w-7:
        b=min(random.choice([8,10,12,15]),x+w-q);k=h*random.uniform(.7,.96);f=random.choice(BK);o+=r(q,y+h-k,b,k,f,'stroke-width="2"')+(p(f"M{q+2} {y+h-k*.75:.0f}h{b-4}M{q+2} {y+h-k*.3:.0f}h{b-4}",e='stroke-width="1.5"') if b>9 else "");q+=b
    return o
def pile(x,y,n,w):
    o=""
    for i in range(n): b=w*random.uniform(.8,1);o+=r(x+(w-b)/2+random.uniform(-4,4),y-13*(i+1),b,13,random.choice(BK),'stroke-width="2" rx="2"')
    return o
