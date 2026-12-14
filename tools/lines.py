# Stitches each route's pieces of track into one path, and measures it.
import json,math
def km(a,b):
    r=math.pi/180;x=(b[0]-a[0])*r*math.cos((a[1]+b[1])/2*r);y=(b[1]-a[1])*r;return 6371*math.hypot(x,y)
def length(p): return sum(km(a,b) for a,b in zip(p,p[1:]))
def relation(city,rid):
    for e in json.load(open(f"raw/{city}-lines.json"))["elements"]:
        if e["id"]==rid: return e
def path(city,rid):
    e=relation(city,rid);ways=[[(g["lon"],g["lat"]) for g in m["geometry"] if g] for m in e["members"] if m["type"]=="way" and m["role"] in("","forward","backward")]
    out=list(ways[0]);gaps=[]
    if len(ways)>1:
        n=ways[1]
        if min(km(out[0],n[0]),km(out[0],n[-1]))<min(km(out[-1],n[0]),km(out[-1],n[-1])): out.reverse()
    for w in ways[1:]:
        if km(out[-1],w[-1])<km(out[-1],w[0]): w=w[::-1]
        d=km(out[-1],w[0]); 
        if d>.05: gaps.append(round(d,2))
        out+=w[1:] if d<.001 else w
    stops=[(m["lon"],m["lat"]) for m in e["members"] if m["type"]=="node" and "stop" in m["role"]]
    return out,stops,gaps
if __name__=="__main__":
    for c in("delhi","mumbai","bengaluru","hyderabad"):
        for e in json.load(open(f"raw/{c}-lines.json"))["elements"]:
            if any(x in (e["tags"].get("name") or "") for x in("RRTS","u/c","Line 11")): continue
            p,s,g=path(c,e["id"]);print(c,e["id"],e["tags"]["name"][:60],"|",round(length(p),2),"km |",len(s),"stops | gaps",g,"| ends apart",round(km(p[0],p[-1]),1))
