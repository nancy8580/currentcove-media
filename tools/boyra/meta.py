import urllib.request,urllib.parse,json,re,time
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
T={"g1":"File:Folland Gnat F.1.jpg","g4":"File:Folland Gnat - Jawaharlal Nehru Museum.JPG","s2":"File:Pakistan Haripur District F-86 Sabre.jpg","rw":"File:Runway - Netaji Subhas Chandra Bose International Airport - Kolkata 2016-08-04 5666.JPG","rw2":"File:Kolkata Airport Runway01.jpg"}
strip=lambda s:re.sub("<[^>]+>","",s or "").strip()
for r in range(40):
  for host in ["en.wikipedia.org","commons.wikimedia.org"]:
    try:
      u=f"https://{host}/w/api.php?"+urllib.parse.urlencode(dict(action="query",titles="|".join(T.values()),prop="imageinfo",iiprop="extmetadata",format="json"))
      x=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read());out={}
      for p in x["query"]["pages"].values():
        m=p["imageinfo"][0]["extmetadata"];out[p["title"]]=dict(lic=m.get("LicenseShortName",{}).get("value"),artist=strip(m.get("Artist",{}).get("value"))[:70],date=strip(m.get("DateTimeOriginal",{}).get("value"))[:25],desc=strip(m.get("ImageDescription",{}).get("value"))[:150])
      json.dump(out,open("meta.json","w"),indent=1);print("OK",flush=True);raise SystemExit
    except SystemExit: raise
    except Exception as e: print(r,host,e,flush=True)
  time.sleep(30)
