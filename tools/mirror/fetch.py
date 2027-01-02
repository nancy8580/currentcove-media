import json,time,subprocess,urllib.parse
fs=["Denge acoustic mirrors -March2005.jpg","200 ft Acoustic mirror at Denge.jpg","ListeningEars(PaulRusson)Mar2005.jpg"]
out={}
for i,f in enumerate(fs):
  for a in range(6):
    u="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",titles="File:"+f,prop="imageinfo",iiprop="url|extmetadata",iiurlwidth=1400,format="json"))
    r=subprocess.run(["curl","-s","-m","30","-A","CurrentCoveBot/1.0 (nancy8580)",u],capture_output=True,text=True).stdout
    try:
      d=json.loads(r);p=list(d['query']['pages'].values())[0];ii=p['imageinfo'][0];m=ii['extmetadata']
      lic=m.get('LicenseShortName',{}).get('value');art=m.get('Artist',{}).get('value','')
      subprocess.run(["curl","-s","-m","60","-A","CurrentCoveBot/1.0 (nancy8580)","-o",f"media/p{i}.jpg",ii['thumburl']])
      out[f]=dict(lic=lic,artist=art,url=ii['descriptionurl']);print(f,lic,art[:120],flush=True);break
    except Exception as e:print('retry',f,r[:80],flush=True);time.sleep(20)
  time.sleep(5)
json.dump(out,open('media/lic.json','w'),indent=1)
