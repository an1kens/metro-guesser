# Downloads what goes under the lines: borders, water, coast, area names.
import json
from fetch import BOX,ask
B={k:",".join(map(str,v)) for k,v in BOX.items()}
Q={
 "admin":'relation["boundary"="administrative"]["admin_level"~"^(4|5|6|7|8)$"];out tags bb;',
 "water":'(way["natural"="water"](if:length()>2500);relation["natural"="water"]["name"];);out geom;',
 "river":'way["waterway"="river"];out geom;',
 "places":'node["place"~"^(city|town|suburb|quarter|neighbourhood)$"]["name"];out;',
}
import os
for c in BOX:
    for k,q in list(Q.items())+([("coast",'way["natural"="coastline"];out geom;')] if c=="mumbai" else []):
        f=f"raw/{c}-{k}.json"
        if os.path.exists(f): continue
        j=ask(f"[out:json][timeout:170][bbox:{B[c]}];{q}")
        if not j: print(c,k,"FAILED");continue
        json.dump(j,open(f,"w"));print(c,k,len(j["elements"]))
