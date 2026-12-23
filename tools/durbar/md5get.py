import sys,hashlib,urllib.request,urllib.parse
k,name,w=sys.argv[1],sys.argv[2].replace(' ','_'),sys.argv[3] if len(sys.argv)>3 else '1280'
h=hashlib.md5(name.encode()).hexdigest();q=urllib.parse.quote(name)
u=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read();open(f"media/{k}.jpg","wb").write(b);print("ok",k,len(b))
except Exception as e: print("fail",k,e)
