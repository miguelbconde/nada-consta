import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await br.new_page(viewport={'width':844,'height':390});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/nc/dist/index.html');await pg.wait_for_timeout(500)
    await pg.screenshot(path='shots/mob_title.png')
    await pg.click('#tcap');await pg.wait_for_timeout(200);await pg.screenshot(path='shots/mob_caps.png')
    await pg.locator('#capList button').nth(4).click();await pg.wait_for_timeout(700)
    for _ in range(6):
      if await pg.is_visible('#tb'): await pg.locator('#catch').dispatch_event('pointerdown')
      await pg.wait_for_timeout(120)
    await pg.evaluate("__G.S.f.acordao=true;__G.S.f.sistemaOk=true;__G.S.inv.push('acordao');setTimeout(()=>__G.perform(__G.BY['terminalJ'],'take'),0)")
    await pg.wait_for_timeout(5000);await pg.fill('#tin','AJUDA');await pg.press('#tin','Enter');await pg.wait_for_timeout(400);await pg.screenshot(path='shots/mob_term.png')
    print(errs);await br.close()
asyncio.run(m())
