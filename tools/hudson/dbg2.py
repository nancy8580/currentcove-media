import asyncio,json,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e))
    await pg.goto("file://"+os.path.abspath('hudson.html'));await pg.wait_for_function("window.go===true",timeout=30000)
    await pg.evaluate("tj=>init(tj)",json.load(open('vo/timing.json')))
    print(await pg.evaluate("[CLP.geometry.attributes.position.count, CLP.material.size]"))
    await pg.evaluate("frame(24)");print(await pg.evaluate("[CLP.visible]"))
    await b.close()
asyncio.run(main())
