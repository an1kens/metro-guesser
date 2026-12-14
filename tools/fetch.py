# Downloads metro routes from OpenStreetMap (Overpass). Run: python3 fetch.py
import json,subprocess,time,sys
BOX={"delhi":(28.35,76.85,28.90,77.60),"mumbai":(18.88,72.75,19.35,73.05),"bengaluru":(12.78,77.40,13.20,77.80),"hyderabad":(17.25,78.28,17.60,78.65)}
HOSTS=["https://overpass-api.de/api/interpreter","https://overpass.kumi.systems/api/interpreter","https://maps.mail.ru/osm/tools/overpass/api/interpreter"]
def ask(q):
    for i in range(6):
        r=subprocess.run(["curl","-s","-m","180","-A","metro-map-builder/1.0","--data-urlencode","data="+q,HOSTS[i%3]],capture_output=True,text=True).stdout
        try:return json.loads(r)
        except Exception: print("retry",HOSTS[i%3],r[:80].replace("\n"," "),file=sys.stderr);time.sleep(8)
if __name__=="__main__":
    for c,b in BOX.items():
        j=ask(f'[out:json][timeout:170][bbox:{",".join(map(str,b))}];relation["route"~"^(subway|light_rail|monorail)$"];out geom;')
        if not j: print(c,"FAILED");continue
        json.dump(j,open(f"raw/{c}-lines.json","w"))
        print("==",c)
        for e in j["elements"]:
            t=e["tags"];print(" ",e["id"],t.get("route"),"|",t.get("ref"),"|",t.get("name"),"|",t.get("colour"),"| ways",sum(m["type"]=="way" and not m["role"] for m in e["members"]),"stops",sum("stop" in m["role"] for m in e["members"]),"|",t.get("from"),"→",t.get("to"))
