# City borders from OpenStreetMap's Nominatim.
import json,subprocess,time,urllib.parse
W={"delhi":["Delhi, India","Gurugram District, Haryana","Faridabad District, Haryana","Gautam Buddha Nagar, Uttar Pradesh","Ghaziabad District, Uttar Pradesh"],"mumbai":["Mumbai Suburban, Maharashtra","Mumbai City District, Maharashtra","Thane District, Maharashtra"],"bengaluru":["Bengaluru, Karnataka, India","Bangalore Urban, Karnataka"],"hyderabad":["Hyderabad, Telangana, India","Greater Hyderabad Municipal Corporation, Telangana"]}
out={}
for c,qs in W.items():
    for q in qs:
        r=subprocess.run(["curl","-s","-m","40","-A","metro-map-builder/1.0","https://nominatim.openstreetmap.org/search?format=jsonv2&limit=4&polygon_geojson=1&polygon_threshold=0.0008&accept-language=en&q="+urllib.parse.quote(q)],capture_output=True,text=True).stdout
        try:j=json.loads(r)
        except Exception: print(q,"FAILED",r[:100]);time.sleep(2);continue
        j=[x for x in j if x["geojson"]["type"] in("Polygon","MultiPolygon")]
        for x in j: print(c,"|",q,"|",x["osm_type"],x["osm_id"],x["category"],x["type"],x.get("addresstype"),x["display_name"][:70],x["boundingbox"])
        out[f"{c}|{q}"]=[dict(id=x["osm_id"],name=x["display_name"],geo=x["geojson"]) for x in j]
        time.sleep(1.5)
json.dump(out,open("raw/borders.json","w"))
