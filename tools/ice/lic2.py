import urllib.request,json,time,random
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
F=["The_Fort_and_the_Hooghly_River_in_Calcutta_(c._1885).jpg"]
out={}
for r in range(30):
  for f in F:
    if f in out: continue
    for u in (f"https://commons.wikimedia.org/w/rest.php/v1/page/File:{f}",f"https://en.wikipedia.org/w/api.php?action=query&titles=File:{f}&prop=imageinfo&iiprop=extmetadata&format=json"):
      try: out[f]=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read().decode()[:6000];print('ok',flush=True);break
      except Exception as e: print('fail',str(e)[:30],flush=True)
      time.sleep(random.uniform(4,9))
  if len(out)==len(F):break
json.dump(out,open('lic2.json','w'))
