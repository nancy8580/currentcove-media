import sys,json,urllib.request,urllib.parse
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
u="https://commons.wikimedia.org/w/rest.php/v1/search/page?"+urllib.parse.urlencode(dict(q=sys.argv[1]+" filetype:bitmap",limit=10))
r=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read())
for x in r["pages"]: print(x["key"])
