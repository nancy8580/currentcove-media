import urllib.request,urllib.parse,json,time,sys
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
for a in range(8):
  try:
    u="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",titles="East India House",prop="images",imlimit=50,format="json"))
    p=list(json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read())["query"]["pages"].values())[0]
    print([i["title"] for i in p.get("images",[])]);break
  except Exception as e: print(e,flush=True);time.sleep(20)
