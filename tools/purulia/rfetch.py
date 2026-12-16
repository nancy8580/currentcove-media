import sys,json,urllib.request,urllib.parse,time,os
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
key,title=sys.argv[1],sys.argv[2]
def get(u):
  for a in range(4):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
    except Exception as e: print(key,e,file=sys.stderr);time.sleep(8*(a+1))
  raise SystemExit("fail "+key)
j=json.loads(get("https://commons.wikimedia.org/w/rest.php/v1/file/"+urllib.parse.quote(title.replace(' ','_'))))
src=(j.get("preferred") or j["original"])["url"]; print(key,src)
open(f"media/{key}.jpg","wb").write(get(src))
