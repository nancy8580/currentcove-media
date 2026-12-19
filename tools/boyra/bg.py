import urllib.request,urllib.parse,json,time,subprocess,os
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
def j(u):return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read())
done=set()
for r in range(30):
  for q in ["Canadair Sabre Pakistan Air Force museum","F-86 Sabre PAF","Dum Dum airport Kolkata 1960s","Kolkata airport runway","Fort William Kolkata"]:
    if q in done: continue
    for u in ["https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",list="search",srsearch=q+" filetype:bitmap",srnamespace=6,srlimit=15,format="json")),
              "https://commons.wikimedia.org/w/rest.php/v1/search/page?"+urllib.parse.urlencode(dict(q=q+" filetype:bitmap",limit=15))]:
      try:
        x=j(u);L=[p.get("title") or p.get("key") for p in (x.get("pages") or x["query"]["search"])];print(q,"::",L,flush=True);done.add(q);break
      except Exception as e: print(q,e,flush=True)
  if not os.path.exists("media/credits.json"):
    subprocess.run(["timeout","60","python3","fetch.py","g4x","File:Folland Gnat - Jawaharlal Nehru Museum.JPG","0"])
  if len(done)==5 and os.path.exists("media/credits.json"): break
  time.sleep(25)
