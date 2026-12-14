# Turns the raw downloads into maps/<city>.json: simple shapes the game can draw.
import json,math,os,sys
from shapely.geometry import shape,Polygon,LineString,MultiPolygon,box,Point
from shapely.ops import polygonize,unary_union,linemerge,transform
from lines import path,length
from fetch import BOX
CITY={"delhi":["delhi|Delhi, India:1942586"],"mumbai":["mumbai|Mumbai Suburban, Maharashtra","mumbai|Mumbai City District, Maharashtra"],"bengaluru":["bengaluru|Bengaluru, Karnataka, India"],"hyderabad":["hyderabad|Hyderabad, Telangana, India:7868535"]}
NEAR={"delhi":["delhi|Gurugram","delhi|Faridabad District, Haryana","delhi|Gautam Buddha Nagar, Uttar Pradesh","delhi|Ghaziabad District, Uttar Pradesh"],"mumbai":["mumbai|Mira-Bhayandar"],"bengaluru":[],"hyderabad":[]}
# id, name, colour on the map, route(s) to draw (joined end to end), other track shown only with the answer, ends
L={"delhi":[("red","Red Line","#e8212e",[447214],[],"Rithala","Shaheed Sthal"),("yellow","Yellow Line","#f2b705",[447210],[],"Samaypur Badli","Millennium City Centre"),("blue","Blue Line","#2f5fd0",[447209],[2535795],"Noida Electronic City","Dwarka Sector 21"),("green","Green Line","#1e8a3c",[8037666],[2535796],"Inderlok","Brigadier Hoshiyar Singh"),("violet","Violet Line","#6a3fa0",[2535797],[],"Kashmere Gate","Raja Nahar Singh"),("pink","Pink Line","#ee6f9e",[8241298],[],"Shiv Vihar","Maujpur-Babarpur"),("magenta","Magenta Line","#b8257a",[8385429],[20300114],"Botanical Garden","Krishna Park Extension"),("airport","Airport Express","#e8730c",[2535798],[],"New Delhi","Dwarka Sector 25")],
"mumbai":[("blue","Blue Line","#2f6fd6",[3808111],[],"Versova","Ghatkopar"),("yellow","Yellow Line","#eeb000",[13989912],[20403808],"Andheri West","Dahisar East"),("red","Red Line","#e0262f",[13989914,20403865],[],"Gundavali","Kashigaon"),("aqua","Aqua Line","#12a3a8",[7898597],[],"Aarey JVLR","Cuffe Parade")],
"bengaluru":[("purple","Purple Line","#7d2a9c",[1798771],[],"Whitefield (Kadugodi)","Challaghatta"),("green","Green Line","#158a3e",[1798772],[],"Madavara","Silk Institute"),("yellow","Yellow Line","#f0b400",[19421927],[],"Rashtreeya Vidyalaya Road","Delta Electronics Bommasandra"),("pink","Pink Line","#ee4f96",[21817259],[],"Kalena Agrahara","S.G. Palya")],
"hyderabad":[("red","Red Line","#dc2430",[8297636],[],"Miyapur","L.B. Nagar"),("blue","Blue Line","#2b62c9",[5468841],[],"Raidurg","Nagole"),("green","Green Line","#1c8b41",[10692235],[],"JBS","MGBS")]}
MOVE={"HITEC City":(78.386,17.456),"Gachibowli":(78.35,17.428),"Koramangala":(77.632,12.941),"Jayanagar":(77.578,12.916),"Gurugram":(77.03,28.455),"Noida":(77.375,28.565),"Ghaziabad":(77.43,28.69),"Electronic City":(77.665,12.845),"Faridabad":(77.335,28.40)}
borders=json.load(open("raw/borders.json"));areas=json.load(open("raw/areas.json"))
load=lambda c,k:json.load(open(f"raw/{c}-{k}.json"))["elements"] if os.path.exists(f"raw/{c}-{k}.json") else []
def geo(key):
    k,_,i=key.partition(":");l=borders[k];x=next((e for e in l if not i or e["id"]==int(i)));return shape(x["geo"]).buffer(0)
def water(c):
    out=[]
    for e in load(c,"water"):
        rings=[]
        if e["type"]=="way": rings=[[(g["lon"],g["lat"]) for g in e["geometry"]]]
        else:
            ls=[LineString([(g["lon"],g["lat"]) for g in m["geometry"] if g]) for m in e["members"] if m["type"]=="way" and m["role"]!="inner" and len(m.get("geometry",[]))>1]
            if ls: out+=list(polygonize(unary_union(ls)))
        out+=[Polygon(r).buffer(0) for r in rings if len(r)>3]
    return unary_union([p for p in out if not p.is_empty])
def coast(c,frame):
    ls=[LineString([(g["lon"],g["lat"]) for g in e["geometry"]]) for e in load(c,"coast")];m=unary_union(ls).intersection(frame);edge=unary_union([m,frame.exterior]);land=[]
    for p in polygonize(edge): # on a map of the coast, land is always to the left of the line
        v=0
        for l in ls:
            for a,b in list(zip(l.coords,l.coords[1:]))[::3]:
                mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1;e=2e-5
                if abs(mx-p.centroid.x)>.5: continue
                if p.covers(Point(mx-dy/n*e,my+dx/n*e)): v+=1
                elif p.covers(Point(mx+dy/n*e,my-dx/n*e)): v-=1
        if v>0: land.append(p)
    return unary_union(land)
os.makedirs("../maps",exist_ok=True)
for c in sys.argv[1:] or CITY:
    city=unary_union([geo(k) for k in CITY[c]]);paths={}
    for i,_,_,main,extra,_,_ in L[c]:
        p=[];st=[]
        for r in main: q,s,_=path(c,r);p+=q;st+=s
        paths[i]=(p,st,[path(c,r)[:2] for r in extra])
    xs=[x for p,_,e in paths.values() for x,_ in p]+[city.bounds[0],city.bounds[2]];ys=[y for p,_,e in paths.values() for _,y in p]+[city.bounds[1],city.bounds[3]]
    k=math.cos(math.radians((min(ys)+max(ys))/2));w=(max(xs)-min(xs))*k;h=max(ys)-min(ys);pad=.04*max(w,h);S=1000/(max(w,h)+2*pad);W=(w+2*pad)*S;H=(h+2*pad)*S
    x0=min(xs)-pad/k;y1=max(ys)+pad;f=lambda x,y:((x-x0)*k*S,(y1-y)*S);frame=box(x0,y1-H/S,x0+W/S/k,y1)
    def d(g,tol=.5,small=0):
        g=transform(lambda x,y,z=None:([f(a,b)[0] for a,b in zip(x,y)],[f(a,b)[1] for a,b in zip(x,y)]),g.intersection(frame)).simplify(tol);out=""
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon":
                if q.area<small: continue
                for r in [q.exterior,*[i for i in q.interiors if Polygon(i).area>8]]: out+="M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in r.coords[:-1])+"Z"
            elif q.geom_type=="LineString" and q.length>2: out+="M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in q.coords)
        return out
    land=coast(c,frame) if c=="mumbai" else None;near=[geo(n) for n in NEAR[c]]
    if land is not None: city=city.intersection(land);near=[n.intersection(land) for n in near]
    river=[LineString([(g["lon"],g["lat"]) for g in e["geometry"]]) for e in load(c,"river") if (e["tags"].get("name:en") or e["tags"].get("name") or "").split(" ")[0] in("Yamuna","Musi","Mithi","Moosi")]
    pts=lambda p,t=.4:[[round(a,1),round(b,1)] for a,b in LineString([f(*q) for q in p]).simplify(t).coords]
    m=dict(w=round(W),h=round(H),kmPerUnit=round(111.32/S,5),land=d(land,.5,4) if land is not None else "",city=d(city,.5,3),near=[d(n) for n in near],water=d(water(c).intersection(land) if land is not None else water(c),.4,14),river=d(linemerge(unary_union(river)) if river else LineString(),.4),
      areas=[[n,*[round(v) for v in f(*MOVE.get(n,(x,y)))]] for n,x,y in areas[c]],
      lines=[dict(id=i,name=n,colour=col,path=pts(paths[i][0]),stops=[[round(v,1) for v in f(*s)] for s in paths[i][1]],extra=[pts(e[0]) for e in paths[i][2]],ends=[a,b],km=round(length(paths[i][0]),1)) for i,n,col,_,_,a,b in L[c]])
    json.dump(m,open(f"../maps/{c}.json","w"),ensure_ascii=False,separators=(",",":"));print(c,m["w"],m["h"],{x:len(m[x]) for x in("land","city","water","river")},[(l["id"],l["km"],len(l["path"]),len(l["stops"])) for l in m["lines"]],os.path.getsize(f"../maps/{c}.json")//1024,"KB")
