import asyncio,json,os,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});await pg.goto("file://"+os.path.abspath('dacca.html'));await pg.wait_for_function("window.go===true");await pg.evaluate("tj=>init(tj)",json.load(open('vo/timing.json')));await pg.evaluate("window.STILL=1")
    for i,h in enumerate([[],['spr']]):
      await pg.evaluate(f"window.DBG={json.dumps(h)}");await pg.evaluate("frame(41)");await pg.screenshot(path=f"st/d{i}.jpg",type="jpeg",quality=60)
    await pg.evaluate("window.DBG=null");await pg.evaluate("frame(1.5)");await pg.screenshot(path="st/d2.jpg",type="jpeg",quality=60)
    await pg.evaluate("frame(29.2)");await pg.screenshot(path="st/d3.jpg",type="jpeg",quality=60)
    await b.close()
asyncio.run(main())
