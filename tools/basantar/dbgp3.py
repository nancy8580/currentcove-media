import asyncio,json,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e));pg.on("console",lambda m:print("CON",m.text) if m.type=="error" else None)
    await pg.goto("file://"+os.path.abspath('basantar.html'));await pg.wait_for_function("window.go===true");await pg.evaluate("tj=>init(tj)",json.load(open('vo/timing.json')))
    await pg.evaluate("window.STILL=1");await pg.evaluate("frame(30.0)");print(await pg.evaluate("(()=>{const g=document.getElementById(\"g\").getContext(\"webgl2\");return Array.from(g.getParameter(g.ALIASED_POINT_SIZE_RANGE))})()"))
    await b.close()
asyncio.run(main())
