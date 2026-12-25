import urllib.request,json,re,time,random
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
F=["Coronation_Chair_-_geograph.org.uk_-_1195395.jpg","Coronation_Chair_and_Stone_of_Scone.jpg","Westminster_abbey_west.jpg","Arbroath_Abbey_-_geograph.org.uk_-_3180.jpg"]
out={}
for r in range(40):
  for f in F:
    if f in out: continue
    for u in (f"https://commons.wikimedia.org/w/rest.php/v1/page/File:{f}",f"https://en.wikipedia.org/w/api.php?action=query&titles=File:{f}&prop=imageinfo&iiprop=extmetadata&format=json"):
      try:
        s=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read().decode()
        out[f]=s[:6000] if 'rest.php' in u else s;print('ok',f,flush=True);break
      except Exception as e: print('fail',f,str(e)[:30],flush=True)
      time.sleep(random.uniform(4,9))
  if len(out)==len(F):break
json.dump(out,open('lic.json','w'))
