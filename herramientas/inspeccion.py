import asyncio, sys, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": int(sys.argv[2]), "height": 900})
        await pg.goto(f"file:///home/claude/rotativa/{sys.argv[1]}.html"); await pg.wait_for_timeout(400)
        print(json.dumps(await pg.evaluate(sys.argv[3]), ensure_ascii=False, indent=1))
        await b.close()
asyncio.run(main())
