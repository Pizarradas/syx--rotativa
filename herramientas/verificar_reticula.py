"""Verificación de la retícula de Rotativa en Chromium (C2, C5, C6, C7, Q5)."""
import asyncio, json
from playwright.async_api import async_playwright
LINEAS = """(sel) => { const out=[]; for (const p of document.querySelectorAll(sel)) {
  const r=document.createRange(); const t=p.firstChild; if(!t||t.nodeType!==3) continue;
  let lineas=[], top=null, n=0;
  for (let i=0;i<t.length;i++){ r.setStart(t,i); r.setEnd(t,i+1); const b=r.getClientRects()[0]; if(!b) continue;
    const y=Math.round(b.top); if(top===null) top=y; if(Math.abs(y-top)>3){ lineas.push(n); n=0; top=y; } n++; }
  lineas.push(n); out.push(...lineas.slice(0,-1)); } return out; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        res = {}
        # C5: medida real del cuerpo de lectura (líneas completas, sin la última de cada párrafo)
        for w in (1440, 1024, 375):
            pg = await b.new_page(viewport={"width": w, "height": 900})
            await pg.goto("file:///home/claude/rotativa/articulo.html"); await pg.wait_for_timeout(500)
            ls = await pg.evaluate(LINEAS, ".rotativa-articulo__cuerpo > p")
            res[f"medida_{w}"] = dict(media=round(sum(ls)/len(ls), 1), max=max(ls), lineas=len(ls))
            await pg.close()
        # Q5 / C6: pista y gutter de layout-grid al ensanchar la ventana, en pasos de 8 px
        pg = await b.new_page(viewport={"width": 320, "height": 900})
        await pg.goto("file:///home/claude/rotativa/index.html"); await pg.wait_for_timeout(500)
        prev = None; caida = 0; minratio = 99; desborde = []
        for w in range(320, 1681, 8):
            await pg.set_viewport_size({"width": w, "height": 900})
            col, gap, over = await pg.evaluate("""() => { const g=document.querySelector('main.layout-grid'); const cs=getComputedStyle(g);
              return [parseFloat(cs.gridTemplateColumns.split(' ')[0]), parseFloat(cs.columnGap), document.documentElement.scrollWidth > innerWidth]; }""")
            if prev and col < prev - 0.05: caida = max(caida, (prev - col) / prev)
            prev = col
            if over: desborde.append(w)
            if w >= 768: minratio = min(minratio, col / gap)   # desde 768 se usan las 12 columnas
        res["Q5_mayor_caida_de_pista"] = f"{caida*100:.2f} %"
        res["C6_columna_entre_gutter_min_desde_768"] = round(minratio, 2)
        res["C2_anchos_con_scroll_horizontal"] = desborde
        # C7: objetivos táctiles
        await pg.set_viewport_size({"width": 375, "height": 900})
        peq = await pg.evaluate("""() => [...document.querySelectorAll('a, button, input')].filter(e => { const r=e.getBoundingClientRect(); return r.width>0 && (r.height<24 || r.width<24); }).map(e => [e.tagName, e.className, e.textContent.trim().slice(0,30), Math.round(e.getBoundingClientRect().width), Math.round(e.getBoundingClientRect().height)])""")
        res["C7_objetivos_menores_de_24px"] = peq[:12]
        res["C7_total"] = len(peq)
        await b.close()
        print(json.dumps(res, ensure_ascii=False, indent=1))
asyncio.run(main())
