import sys,json,urllib.request,urllib.parse
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
q=sys.argv[1]
u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",list="search",srsearch=q,srnamespace=6,srlimit=12,format="json"))
r=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read())
for x in r["query"]["search"]: print(x["title"])
