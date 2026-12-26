import urllib.request,urllib.parse,json,time,sys
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
for q in sys.argv[1:]:
  for u in (f"https://commons.wikimedia.org/w/rest.php/v1/search/page?q={urllib.parse.quote(q+' filetype:bitmap')}&limit=10",
            f"https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch={urllib.parse.quote(q)}&format=json&srlimit=10"):
    try:
      s=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read())
      r=[p['title'] for p in s.get('pages',[])] or [p['title'] for p in s.get('query',{}).get('search',[])]
      print(q,'=>',r,flush=True);break
    except Exception as e: print(q,'fail',str(e)[:40],flush=True)
    time.sleep(3)
