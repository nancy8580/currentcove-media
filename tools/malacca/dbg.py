import asyncio,sys,json,os
from playwright.async_api import async_playwright
tj=json.load(open('vo/timing.json'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e))
    await pg.goto("file://"+os.path.abspath('malacca.html'));await pg.wait_for_function("window.go===true");await pg.evaluate("tj=>init(tj)",tj);await pg.evaluate("window.STILL=1")
    t=float(sys.argv[1])
    for i,js in enumerate(sys.argv[2:]):
      await pg.evaluate(js);await pg.evaluate(f"frame({t})");await pg.screenshot(path=f"st/d_{i}.jpg",type="jpeg",quality=60)
    await b.close()
asyncio.run(main())
