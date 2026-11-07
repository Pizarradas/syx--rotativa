"""Imágenes de muestra de Rotativa: composiciones geométricas en dos tintas más bermellón.
Regla de la identidad: todo corte va a 14° (el ángulo de los terminales de Galerada)."""
import math, random
PAPEL, PAPEL2, TINTA, TINTA2, BER, PIZ = "#faf6ef", "#e5dfd4", "#1a1511", "#524c47", "#c82e0b", "#2a4b66"
T = math.tan(math.radians(14))
def svg(w, h, cuerpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{titulo}">'
            f'<title>{titulo}</title><rect width="{w}" height="{h}" fill="{PAPEL2}"/>{cuerpo}</svg>')
def corte(x, y, w, h, c):  # paralelogramo con lados a 14°
    d = h * T
    return f'<path d="M{x+d:.1f} {y}H{x+w+d:.1f}L{x+w:.1f} {y+h}H{x:.1f}Z" fill="{c}"/>'
W, H = 1200, 800
def pleno():
    s = ""; cx, cy = 600, 720
    for i, r in enumerate(range(140, 620, 48)):
        s += f'<path d="M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="{TINTA if i%3 else BER}" stroke-width="{18 if i%3 else 26}"/>'
    s += corte(0, 720, 1200, 80, TINTA)
    return svg(W, H, s, "Hemiciclo abstracto: arcos concéntricos")
def puerto():
    random.seed(4); s = ""
    for fila in range(6):
        for col in range(9):
            if random.random() < 0.78:
                c = random.choice([TINTA, TINTA2, PIZ, TINTA, BER if random.random() < 0.12 else TINTA2])
                s += corte(60 + col * 122, 520 - fila * 84, 112, 72, c)
    s += f'<rect y="604" width="1200" height="196" fill="{TINTA}"/>'
    for i in range(12): s += f'<rect x="{i*100+20}" y="650" width="60" height="6" fill="{PAPEL}"/>'
    return svg(W, H, s, "Contenedores apilados en un puerto")
def lluvia():
    s = f'<rect width="1200" height="800" fill="{PIZ}"/>'
    random.seed(9)
    for i in range(140):
        x, y, l = random.uniform(-100, 1250), random.uniform(-50, 800), random.uniform(60, 180)
        s += f'<line x1="{x}" y1="{y}" x2="{x - l*T:.1f}" y2="{y + l}" stroke="{PAPEL}" stroke-width="3" opacity="{random.uniform(.3,.9):.2f}"/>'
    s += f'<circle cx="880" cy="250" r="120" fill="{BER}"/>' + corte(0, 640, 1200, 160, TINTA)
    return svg(W, H, s, "Lluvia sobre un horizonte")
def mercado():
    s = ""; vals = [3.1, 3.4, 2.9, 2.6, 2.8, 2.4, 2.2, 2.5, 2.1, 1.9, 2.0, 1.8]
    for i, v in enumerate(vals):
        h = v * 180; s += corte(80 + i * 88, 700 - h, 64, h, BER if i == len(vals) - 1 else TINTA)
    s += f'<rect x="60" y="700" width="1080" height="4" fill="{TINTA}"/>'
    return svg(W, H, s, "Barras descendentes de un indicador económico")
def aulas():
    s = ""
    for r in range(5):
        for c in range(8):
            x, y = 90 + c * 132, 110 + r * 120
            s += f'<rect x="{x}" y="{y}" width="96" height="60" fill="{TINTA if (r+c)%5 else BER}"/>'
            s += f'<rect x="{x+30}" y="{y+66}" width="36" height="24" fill="{TINTA2}"/>'
    return svg(W, H, s, "Pupitres ordenados en filas")
def satelite():
    s = f'<rect width="1200" height="800" fill="{TINTA}"/>'
    random.seed(2)
    for i in range(90): s += f'<circle cx="{random.uniform(0,1200):.0f}" cy="{random.uniform(0,800):.0f}" r="{random.uniform(1,3):.1f}" fill="{PAPEL}"/>'
    s += f'<circle cx="420" cy="980" r="560" fill="{PIZ}"/>' + corte(700, 260, 220, 90, PAPEL2) + corte(950, 280, 120, 50, BER)
    return svg(W, H, s, "Satélite sobre la curva de la Tierra")
def tren():
    s = corte(-40, 360, 1280, 170, TINTA) + f'<rect y="560" width="1200" height="10" fill="{TINTA}"/>'
    for i in range(9): s += corte(60 + i * 128, 395, 90, 60, PAPEL)
    s += corte(1040, 360, 160, 170, BER)
    for i in range(30): s += f'<rect x="{i*42}" y="590" width="24" height="8" fill="{TINTA2}"/>'
    return svg(W, H, s, "Tren en movimiento")
def museo():
    s = ""
    for i, (x, w, c) in enumerate([(120, 260, TINTA), (440, 320, BER), (820, 260, PIZ)]):
        s += f'<rect x="{x}" y="200" width="{w}" height="340" fill="{PAPEL}" stroke="{TINTA}" stroke-width="14"/>' + corte(x + 40, 260, w - 80, 220, c)
    s += f'<rect y="640" width="1200" height="160" fill="{TINTA2}"/>'
    return svg(W, H, s, "Sala de museo con tres cuadros")
def retrato(seed, nombre):
    random.seed(seed); c = random.choice([TINTA, PIZ, TINTA2])
    s = f'<rect width="200" height="200" fill="{PAPEL2}"/><circle cx="100" cy="80" r="40" fill="{c}"/>' + \
        f'<path d="M30 200C30 140 170 140 170 200Z" fill="{c}"/>' + corte(120, 20, 50, 16, BER)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="{nombre}"><title>{nombre}</title>{s}</svg>'
piezas = dict(pleno=pleno, puerto=puerto, lluvia=lluvia, mercado=mercado, aulas=aulas, satelite=satelite, tren=tren, museo=museo)
for n, f in piezas.items(): open(f"/home/claude/rotativa/img/{n}.svg", "w").write(f())
for i in range(1, 5): open(f"/home/claude/rotativa/img/firma-{i}.svg", "w").write(retrato(i * 7, "Ilustración de firma"))
# símbolo: cilindro de rotativa con un corte a 14°
def simbolo(fondo=BER, corte_c=PAPEL):
    """Disco (el cilindro de la rotativa) atravesado por una banda de papel a 14°:
    banda = 1/8 del diámetro, centrada; el ángulo es el CORTE de Galerada."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><clipPath id="d"><circle cx="32" cy="32" r="32"/></clipPath></defs>'
            f'<circle cx="32" cy="32" r="32" fill="{fondo}"/><g clip-path="url(#d)"><rect x="-8" y="28" width="80" height="8" fill="{corte_c}" transform="rotate(-14 32 32)"/></g></svg>')
open("/home/claude/rotativa/img/simbolo.svg", "w").write(simbolo())
open("/home/claude/rotativa/img/simbolo-tinta.svg", "w").write(simbolo(TINTA, PAPEL))
print("ok")
