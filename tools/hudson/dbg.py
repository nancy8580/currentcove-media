import asyncio,sys,json,os
from playwright.async_api import async_playwright
# usage: dbg.py out.jpg t "[camo array]" ["js before"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e));pg.on("console",lambda m:print("CON",m.text) if m.type=="error" else None)
    await pg.goto("file://"+os.path.abspath('hudson.html'));await pg.wait_for_function("window.go===true",timeout=30000)
    await pg.evaluate("tj=>init(tj)",json.load(open('vo/timing.json')));await pg.evaluate("window.STILL=1")
    if len(sys.argv)>3 and sys.argv[3]!='-':await pg.evaluate(f"window.CAMO={sys.argv[3]}")
    if len(sys.argv)>4:await pg.evaluate(sys.argv[4])
    await pg.evaluate(f"frame({sys.argv[2]})");await pg.screenshot(path=sys.argv[1],type="jpeg",quality=75)
    await b.close()
asyncio.run(main())
