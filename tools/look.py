import json,sys
for c in sys.argv[1:]:
    m=json.load(open(f"../maps/{c}.json"));s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{m["w"]}" height="{m["h"]}" viewBox="0 0 {m["w"]} {m["h"]}"><rect width="100%" height="100%" fill="{"#bcdfe6" if m["land"] else "#f6f2e6"}"/><path d="{m["land"]}" fill="#f6f2e6"/>'+"".join(f'<path d="{n}" fill="#eee7d3" stroke="#b7ad93"/>' for n in m["near"])+f'<path d="{m["city"]}" fill="#fffdf5" stroke="#777" stroke-width="2"/><path d="{m["water"]}" fill="#9cd0dc"/><path d="{m["river"]}" fill="none" stroke="#9cd0dc" stroke-width="4"/>'
    for l in m["lines"]:
        s+=f'<polyline points="{" ".join(f"{a},{b}" for a,b in l["path"])}" fill="none" stroke="{l["colour"]}" stroke-width="5"/>'+"".join(f'<polyline points="{" ".join(f"{a},{b}" for a,b in e)}" fill="none" stroke="{l["colour"]}" stroke-width="5" stroke-dasharray="8"/>' for e in l["extra"])
    s+="".join(f'<text x="{x}" y="{y}" font-size="18" text-anchor="middle" font-family="Helvetica">{n}</text>' for n,x,y in m["areas"])+"</svg>";open(f"/private/tmp/claude-501/s/395299497537/scratchpad/{c}.svg","w").write(s)
