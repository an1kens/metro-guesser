import json,subprocess,time,urllib.parse
def get(u):
    for _ in range(4):
        r=subprocess.run(["curl","-s","-m","40","-A","metro-map-builder/1.0",u],capture_output=True,text=True).stdout
        try:return json.loads(r)
        except Exception: time.sleep(4)
H="https://nominatim.openstreetmap.org/"
b=json.load(open("raw/borders.json"))
for k,i in {"delhi|Gurugram":"R3577685","mumbai|Mira-Bhayandar":"R13180677"}.items():
    x=get(H+f"lookup?osm_ids={i}&format=jsonv2&polygon_geojson=1&polygon_threshold=0.0008&accept-language=en");b[k]=[dict(id=x[0]["osm_id"],name=x[0]["display_name"],geo=x[0]["geojson"])];print(k,x[0]["display_name"]);time.sleep(1.5)
json.dump(b,open("raw/borders.json","w"))
P={"delhi":["Rohini","Narela","Dwarka","Connaught Place","Chandni Chowk","Saket","Noida","Gurugram","Ghaziabad","Faridabad"],"mumbai":["Colaba","Dadar","Bandra West","Andheri","Borivali","Kurla","Powai","Mulund"],"bengaluru":["Majestic","Indiranagar","Koramangala","Whitefield","Yelahanka","Jayanagar","Electronic City","Hebbal","Kengeri"],"hyderabad":["Charminar","Secunderabad","HITEC City","Kukatpally","LB Nagar","Uppal","Banjara Hills","Gachibowli"]}
o={}
for c,l in P.items():
    o[c]=[]
    for n in l:
        j=get(H+"search?format=jsonv2&limit=1&accept-language=en&q="+urllib.parse.quote(f"{n}, {c}, India" if n not in("Noida","Gurugram","Ghaziabad","Faridabad") else n+", India"));time.sleep(1.2)
        if j: o[c].append([n,float(j[0]["lon"]),float(j[0]["lat"])]);print(c,n,j[0]["lon"],j[0]["lat"],j[0]["type"],j[0]["display_name"][:60])
        else: print(c,n,"NONE")
json.dump(o,open("raw/areas.json","w"))
