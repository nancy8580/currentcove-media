import sys,json,urllib.request,urllib.parse,time
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
for t in sys.argv[1:]:
  u="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",titles=t,prop="images",imlimit=60,format="json",redirects=1))
  for a in range(4):
    try:
      x=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read());p=list(x["query"]["pages"].values())[0];print(t,'::',[i["title"][5:] for i in p.get("images",[]) if not i["title"].endswith('.svg')]);break
    except Exception as e: print(t,e);time.sleep(8)
  time.sleep(2)
