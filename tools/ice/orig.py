import sys,hashlib,urllib.request,urllib.parse,os,time,random
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
pairs=[a.split('=',1) for a in sys.argv[1:]]
for rnd in range(60):
  left=[(k,n) for k,n in pairs if not os.path.exists(f"media/{k}.jpg")]
  if not left: break
  for k,n in left:
    n=n.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=urllib.parse.quote(n)
    for u in (f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}", f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1280px-{q}"):
      try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
        if len(b)>20000: open(f"media/{k}.jpg","wb").write(b);print("ok",k,len(b),flush=True);break
      except Exception as e: print("fail",k,str(e)[:40],flush=True)
      time.sleep(random.uniform(4,10))
