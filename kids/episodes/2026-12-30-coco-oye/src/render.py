import asyncio, subprocess, sys, json
from playwright.async_api import async_playwright
OUT=sys.argv[1]; FPS=30; tj=json.load(open('timing.json')); T=tj['TOTAL']
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
async def page(b):
    pg=await b.new_page(viewport={"width":1080,"height":1920})
    pg.on("pageerror",lambda e:print("ERR",e)); pg.on("console",lambda m:print("CON",m.text) if m.type in("error","warning") else None)
    await pg.goto("http://127.0.0.1:8765/ep.html"); await pg.wait_for_function("window.go===true",timeout=120000)
    await pg.evaluate("document.fonts.ready"); return pg
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS); pg=await page(b)
        json.dump(await pg.evaluate("getSFX()"),open("sfx.json","w"))
        if "--stills" in sys.argv:
            await pg.evaluate("window.STILL=1")
            for i,t in enumerate(float(x) for x in sys.argv[3].split(',')):
                import time as _t; _a=_t.time(); await pg.evaluate(f"frame({t})"); print("frame",t,round(_t.time()-_a,2),flush=True); await pg.screenshot(path=f"{OUT}_{i:02d}.jpg",type="jpeg",quality=80)
        else:
            a,bnd=int(sys.argv[2]),int(sys.argv[3])  # frame range
            v=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
            for fr in range(a,min(bnd,int(round(T*FPS)))):
                await pg.evaluate(f"frame({fr/FPS:.4f})"); v.stdin.write(await pg.screenshot(type="jpeg",quality=92))
                if fr%150==0: print(OUT,fr,flush=True)
            v.stdin.close(); v.wait()
        await b.close()
asyncio.run(main())
