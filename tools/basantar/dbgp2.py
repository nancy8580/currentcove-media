import asyncio,json,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg=await b.new_page(viewport={"width":1080,"height":1920});pg.on("pageerror",lambda e:print("ERR",e));pg.on("console",lambda m:print("CON",m.text) if m.type in("error","warning") and 'GL Driver' not in m.text else None)
    await pg.goto("file://"+os.path.abspath('basantar.html'));await pg.wait_for_function("window.go===true");await pg.evaluate("tj=>init(tj)",json.load(open('vo/timing.json')))
    await pg.evaluate("window.STILL=1");
    await pg.evaluate("frame(29.8)");await pg.screenshot(path='st/dbg1.jpg',type='jpeg')
    await pg.evaluate("{SM.m.fragmentShader=SM.m.fragmentShader.replace('gl_FragColor=vec4(mix(fogC,vC.rgb,vF),t.a*vC.a);','gl_FragColor=vec4(1.,0.,0.,t.a*vC.a);');SM.m.needsUpdate=true}");await pg.evaluate("frame(29.8)");await pg.screenshot(path='st/dbg2.jpg',type='jpeg')
    await b.close()
asyncio.run(main())
