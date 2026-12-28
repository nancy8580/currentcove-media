import asyncio,subprocess,sys,json,os
from playwright.async_api import async_playwright
H=os.path.abspath('bridge_example.html');OUT=sys.argv[1];FPS=30;tj=json.load(open('vo/timing.json'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e));pg.on("console",lambda m:print("CON",m.text) if m.type in ("error","warning") else None)
    await pg.goto("file://"+H+("#"+os.environ["THEME"] if os.environ.get("THEME") else ""));await pg.wait_for_function("window.go===true",timeout=30000);await pg.wait_for_timeout(400)
    await pg.evaluate("tj=>init(tj)",tj);T=tj['TOTAL'];json.dump(await pg.evaluate("window.SFX"),open("vo/sfx.json","w"))
    if len(sys.argv)>2:
      await pg.evaluate("window.STILL=1")
      for i,t in enumerate(map(float,sys.argv[2].split(','))):
        await pg.evaluate(f"frame({t})");await pg.screenshot(path=f"{OUT}_{i:02d}.jpg",type="jpeg",quality=70)
    else:
      v=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
      for fr in range(int(T*FPS)):
        await pg.evaluate(f"frame({fr/FPS:.4f})");v.stdin.write(await pg.screenshot(type="jpeg",quality=92))
      v.stdin.close();v.wait();print("done")
    await b.close()
asyncio.run(main())
