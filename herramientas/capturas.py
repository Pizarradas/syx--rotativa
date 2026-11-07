import sys, asyncio
from playwright.async_api import async_playwright
paginas = sys.argv[1].split(","); anchos = [int(x) for x in sys.argv[2].split(",")]; tema = sys.argv[3] if len(sys.argv) > 3 else "light"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for pag in paginas:
            for w in anchos:
                pg = await b.new_page(viewport={"width": w, "height": 900}, color_scheme=tema)
                await pg.goto(f"file:///home/claude/rotativa/{pag}.html")
                await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')"); await pg.wait_for_timeout(700)
                await pg.screenshot(path=f"/tmp/cap-{pag}-{w}-{tema}.png", full_page=True)
                over = await pg.evaluate("document.documentElement.scrollWidth > innerWidth")
                fuente = await pg.evaluate("document.fonts.check('16px Galerada')")
                print(pag, w, tema, "desborda" if over else "ok", "fuente", fuente)
                await pg.close()
        await b.close()
asyncio.run(main())
