import hashlib,urllib.request,urllib.parse,time,sys,os
H={"User-Agent":"CurrentCoveBot/1.0 (https://github.com/nancy8580/currentcove-media; nancy8580)"}
L=[("armoury","Chittagong Armoury, Bengal Presidency.jpg"),("wanted","Surya Sen wanted 22 June 1932.jpg"),("letter","Masterda Surya Sen's letter to his elder brother, Chandra kumar Sen.jpg"),("map","Fragment of map of Chittagong (Bengal).jpg")]
end=time.time()+600
while time.time()<end and any(not os.path.exists(f"media/{k}.jpg") for k,_ in L):
  for key,n in L:
    if os.path.exists(f"media/{key}.jpg"):continue
    n2=n.replace(' ','_');h=hashlib.md5(n2.encode()).hexdigest();q=urllib.parse.quote(n2)
    for u in [f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{sz}px-{q}" for sz in (960,500)]+[f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}",f"https://upload.wikimedia.org/wikipedia/en/{h[0]}/{h[:2]}/{q}"]:
      try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30).read();open(f"media/{key}.jpg","wb").write(b);print(time.strftime('%X'),key,u,len(b),flush=True);break
      except Exception as e: print(time.strftime('%X'),key,str(e)[:60],flush=True)
      time.sleep(12)
    time.sleep(15)
