"""OKLCH → sRGB (CSS Color 4) y contraste WCAG 2.x entre pares de colores de la identidad."""
import math, sys
def oklch_rgb(L, C, h):
    a, b = C*math.cos(math.radians(h)), C*math.sin(math.radians(h))
    l_ = L + 0.3963377774*a + 0.2158037573*b
    m_ = L - 0.1055613458*a - 0.0638541728*b
    s_ = L - 0.0894841775*a - 1.2914855480*b
    l, m, s = l_**3, m_**3, s_**3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s
    g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s
    bb = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    return [min(1, max(0, v)) for v in (r, g, bb)]
def lum(lin):  # oklch_rgb ya devuelve sRGB lineal
    r, g, b = lin; return 0.2126*r + 0.7152*g + 0.0722*b
def gamma(c): return 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4) - 0.055
def ratio(c1, c2):
    a, b = lum(oklch_rgb(*c1)), lum(oklch_rgb(*c2)); a, b = max(a, b), min(a, b)
    return (a+0.05)/(b+0.05)
def hexa(c): return "#" + "".join(f"{round(gamma(v)*255):02x}" for v in oklch_rgb(*c))
P = {
 "papel": (0.975, 0.010, 85), "papel-2": (0.945, 0.014, 85), "papel-3": (0.905, 0.016, 80),
 "tinta": (0.20, 0.012, 60), "tinta-2": (0.42, 0.012, 60), "tinta-3": (0.52, 0.012, 60),
 "bermellon": (0.545, 0.195, 33), "bermellon-osc": (0.46, 0.17, 33),
 "noche": (0.175, 0.010, 60), "noche-2": (0.215, 0.012, 60), "noche-3": (0.26, 0.012, 60),
 "luz": (0.93, 0.010, 85), "luz-2": (0.76, 0.012, 80), "luz-3": (0.67, 0.012, 80),
 "bermellon-claro": (0.72, 0.15, 38),
 "pizarra": (0.40, 0.06, 245), "pizarra-claro": (0.74, 0.07, 245),
}
for k, v in P.items(): print(f"{k:16} oklch({v[0]} {v[1]} {v[2]}) {hexa(v)}")
pares = [("tinta","papel"),("tinta-2","papel"),("tinta-3","papel"),("bermellon","papel"),("bermellon-osc","papel"),
         ("papel","bermellon"),("tinta-2","papel-2"),("tinta-3","papel-3"),("pizarra","papel"),
         ("luz","noche"),("luz-2","noche"),("luz-3","noche"),("bermellon-claro","noche"),("noche","bermellon-claro"),("luz-2","noche-3"),("pizarra-claro","noche")]
for a, b in pares: print(f"{a:16} sobre {b:10} {ratio(P[a], P[b]):5.2f}")
