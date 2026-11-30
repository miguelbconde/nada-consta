import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await br.new_page(viewport={'width':1280,'height':720});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/nc/dist/index.html');await pg.wait_for_timeout(500)
    await pg.click('#tcap');await pg.wait_for_timeout(200);await pg.screenshot(path='shots/caps.png')
    await pg.click('button[data-cap=sobreloja]');await pg.wait_for_timeout(800)
    for _ in range(4):
      if await pg.is_visible('#tb'): await pg.locator('#catch').dispatch_event('pointerdown')
      await pg.wait_for_timeout(150)
    print(await pg.evaluate('JSON.stringify({r:__G.S.room,inv:__G.S.inv,idle:__G.idle})'))
    await pg.screenshot(path='shots/capsob.png');print('ERRS',errs);await br.close()
asyncio.run(m())
