"""Construye las páginas de Rotativa con una cabecera y un pie comunes.
Contenido de muestra: noticias ficticias, sin personas reales."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FECHA = "Sábado, 7 de noviembre de 2026"
SECCIONES = ["Portada", "España", "Internacional", "Economía", "Sociedad", "Ciencia", "Cultura", "Deportes", "Opinión"]

def marca(clase=""):
    return (f'<span class="rotativa-marca {clase}"><img class="rotativa-marca__simbolo" src="img/simbolo.svg" alt="" width="64" height="64">'
            f'Rotativa</span>')

def cabecera(actual="Portada"):
    nav = "".join(
        f'<li><a class="rotativa-secciones__enlace" href="{"index.html" if s == "Portada" else "#"}"'
        f'{" aria-current=\"page\"" if s == actual else ""}>{s}</a></li>' for s in SECCIONES)
    return f'''<a class="rotativa-salto" href="#contenido">Saltar al contenido</a>
<header class="rotativa-cabecera">
  <div class="layout-grid">
    <div class="layout-grid__col-xs-12">
      <div class="rotativa-cabecera__servicio">
        <p class="rotativa-cabecera__fecha">{FECHA} · Edición España</p>
        <div class="rotativa-cabecera__acciones">
          <button class="atom-btn atom-btn--circle atom-btn--size-sm" type="button" data-rotativa-tema aria-pressed="false" aria-label="Cambiar a modo oscuro"><span class="atom-icon atom-icon--lc-moon" aria-hidden="true"></span></button>
          <a class="atom-btn atom-btn--tertiary atom-btn--size-sm" href="#">Entrar</a>
          <a class="atom-btn atom-btn--primary atom-btn--filled atom-btn--size-sm" href="#">Suscríbete</a>
        </div>
      </div>
      <div class="rotativa-cabecera__marca"><a href="index.html" aria-label="Rotativa, portada">{marca()}</a></div>
      <p class="rotativa-cabecera__lema">Diario independiente de información general</p>
      <nav class="rotativa-secciones" aria-label="Secciones"><ul class="rotativa-secciones__lista">{nav}</ul></nav>
    </div>
  </div>
</header>'''

def pie():
    cols = {
        "Secciones": SECCIONES[1:],
        "Servicios": ["Boletines", "Hemeroteca", "Podcast", "Edición impresa", "Juegos"],
        "Rotativa": ["Quiénes somos", "Libro de estilo", "Identidad visual", "Contacto", "Trabaja con nosotros"],
        "Legal": ["Aviso legal", "Privacidad", "Cookies", "Accesibilidad"],
    }
    bloques = "".join(
        f'<div class="layout-grid__col-xs-6 layout-grid__col-md-3"><h2 class="rotativa-pie__titulo">{t}</h2><ul class="rotativa-pie__lista">'
        + "".join(f'<li><a href="{"identidad.html" if i == "Identidad visual" else "#"}">{i}</a></li>' for i in items) + "</ul></div>"
        for t, items in cols.items())
    return f'''<footer class="rotativa-pie">
  <div class="layout-grid">
    <div class="layout-grid__col-xs-12">{marca("rotativa-marca--compacta")}</div>
    {bloques}
    <p class="layout-grid__col-xs-12 rotativa-pie__legal">© 2026 Rotativa (nombre provisional). Contenido de muestra: las noticias, firmas e imágenes son ficticias. Tipografía Galerada v0.5. Construido sobre SYX 5.1. Diseñado y desarrollado por José Luis Pizarro.</p>
  </div>
</footer>'''

def pagina(nombre, titulo, descripcion, cuerpo, actual="Portada", hojas=()):
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="img/simbolo.svg" type="image/svg+xml">
<link rel="preload" href="fonts/galerada.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/syx.css">
<link rel="stylesheet" href="css/rotativa.css">{"".join(f'\n<link rel="stylesheet" href="css/{h}.css">' for h in hojas)}
<script src="js/rotativa.js" defer></script>
</head>
<body class="rotativa-pagina">
{cabecera(actual)}
{cuerpo}
{pie()}
</body>
</html>
'''
    (RAIZ / nombre).write_text(html, encoding="utf-8")
    print("escrito", nombre)

def pieza(cols, titulo, antetitulo="", entradilla="", firma="", img=None, pie_foto="", mod="", retrato=None, h="h3"):
    media = (f'<figure class="rotativa-pieza__media"><img class="rotativa-pieza__img" src="img/{img}.svg" alt="" width="1200" height="800" loading="lazy">'
             + (f'<figcaption class="rotativa-pieza__pie">{pie_foto}</figcaption>' if pie_foto else "") + '</figure>') if img else ""
    ret = f'<img class="rotativa-pieza__retrato" src="img/{retrato}.svg" alt="" width="200" height="200" loading="lazy">' if retrato else ""
    principal = "rotativa-pieza--principal" in mod
    texto = (f'<p class="rotativa-pieza__antetitulo">{antetitulo}</p>' if antetitulo else '') + \
        f'<{h} class="rotativa-pieza__titulo"><a href="articulo.html">{titulo}</a></{h}>' + \
        (f'<p class="rotativa-pieza__entradilla">{entradilla}</p>' if entradilla else '') + \
        (f'<p class="rotativa-pieza__firma">{firma}</p>' if firma else '')
    # en la principal el titular va antes que la imagen, también en el DOM (orden visual = orden de lectura)
    return f'<article class="{cols} rotativa-pieza {mod}">' + (texto + media if principal else media + ret + texto) + '</article>'

def bloque(titulo, mas="Ver sección"):
    return f'''<div class="layout-grid__col-xs-12 rotativa-bloque"><div class="rotativa-bloque__cabecera"><h2 class="rotativa-bloque__titulo">{titulo}</h2><a class="rotativa-bloque__mas" href="#">{mas} →</a></div></div>'''

# ─────────────── Portada ───────────────
C4 = "layout-grid__col-xs-12 layout-grid__col-sm-6 layout-grid__col-lg-3"
portada = f'''<main id="contenido" class="layout-grid">
  <div class="layout-grid__col-xs-12 rotativa-ultima" role="region" aria-label="Última hora">
    <span class="rotativa-ultima__etiqueta">Última hora</span>
    <p class="rotativa-ultima__texto"><a href="articulo.html">El Congreso aprueba la ley de vivienda asequible con 182 votos a favor</a></p>
  </div>
  <h1 class="syx-sr-only">Rotativa, portada del {FECHA}</h1>
  {pieza("layout-grid__col-xs-12 layout-grid__col-md-8", "El Congreso aprueba la ley de vivienda asequible tras dos años de negociación",
         "Política", "La norma limita la subida de los alquileres en zonas tensionadas, crea un parque público de 180.000 pisos en diez años y obliga a las comunidades a publicar sus listas de espera.",
         "<b>Marta Ibarra</b> · Madrid · Actualizado a las 13:42", "pleno", "El hemiciclo durante la votación final. Imagen de muestra.", "rotativa-pieza--principal", h="h2")}
  <div class="layout-grid__col-xs-12 layout-grid__col-md-4 rotativa-pila rotativa-pila--filete">
    {pieza("", "Las comunidades tendrán seis meses para declarar sus zonas tensionadas", "Las claves", "", "<b>Redacción</b>", mod="rotativa-pieza--secundaria")}
    {pieza("", "El puerto de Valencia bate su récord de mercancías en octubre", "Economía", "El tráfico de contenedores crece un 9 % y deja atrás el bache del verano.", "<b>Andrés Llorente</b>", "puerto", mod="rotativa-pieza--secundaria")}
    {pieza("", "La Aemet activa el aviso naranja por lluvias en el litoral mediterráneo", "Tiempo", "", "<b>Redacción</b>", mod="rotativa-pieza--breve")}
    <aside class="rotativa-boletin" aria-labelledby="boletin-t">
      <h2 class="rotativa-boletin__titulo" id="boletin-t">La primera, cada mañana</h2>
      <p class="rotativa-boletin__texto">Las cinco noticias que importan, a las 7:00. Sin ruido.</p>
      <form class="rotativa-boletin__form" action="#" onsubmit="return false">
        <div class="mol-form-field"><label class="atom-label" for="boletin-email">Correo electrónico</label><input class="atom-input" id="boletin-email" type="email" autocomplete="email"></div>
        <button class="atom-btn atom-btn--primary atom-btn--filled" type="submit">Apúntate</button>
      </form>
    </aside>
  </div>

  {bloque("Lo último")}
  {pieza(C4, "Los institutos ensayan un horario que retrasa la entrada a las 9:00", "Educación", "Treinta centros de cuatro comunidades miden el efecto en el rendimiento.", "<b>Lucía Ferrer</b>", "aulas")}
  {pieza(C4, "La red de cercanías estrena trenes con el doble de plazas", "Transporte", "Las primeras unidades circulan desde el lunes en tres líneas.", "<b>Iker Arrieta</b>", "tren")}
  {pieza(C4, "Un satélite español medirá la humedad del suelo agrícola", "Ciencia", "La misión, de bajo coste, dará datos a 400 cooperativas.", "<b>Noa Castells</b>", "satelite")}
  {pieza(C4, "Los museos públicos amplían su horario de tarde hasta las 22:00", "Cultura", "La medida se aplicará de jueves a sábado durante un año de prueba.", "<b>Elena Vidal</b>", "museo")}

  {bloque("Opinión", "Todas las firmas")}
  {pieza(C4, "Una ley no construye casas: la gestión, sí", "Tribuna", "", "<b>Clara Montes</b>", mod="rotativa-pieza--opinion", retrato="firma-1")}
  {pieza(C4, "El horario escolar es una decisión de salud pública", "Columna", "", "<b>Javier Soler</b>", mod="rotativa-pieza--opinion", retrato="firma-2")}
  {pieza(C4, "Lo que el puerto nos dice de la economía real", "Análisis", "", "<b>Ana Ruiz</b>", mod="rotativa-pieza--opinion", retrato="firma-3")}
  {pieza(C4, "Elogio del museo abierto de noche", "Columna", "", "<b>Pablo Navas</b>", mod="rotativa-pieza--opinion", retrato="firma-4")}

  {bloque("Economía")}
  {pieza("layout-grid__col-xs-12 layout-grid__col-md-8", "La inflación baja al 1,8 % y encadena cinco meses de moderación", "Precios",
         "La energía y los alimentos frescos tiran a la baja; la subyacente se mantiene en el 2,4 %.", "<b>Andrés Llorente</b> · Madrid", "mercado", mod="rotativa-pieza--lateral")}
  <figure class="layout-grid__col-xs-12 layout-grid__col-md-4 rotativa-datos rotativa-pila--filete" aria-labelledby="datos-t">
    <p class="rotativa-pieza__antetitulo" id="datos-t">IPC interanual, últimos 12 meses</p>
    <p class="rotativa-datos__cifra">1,8 %</p>
    <div class="rotativa-datos__barras" role="img" aria-label="Barras mensuales del IPC, de 3,1 % hace doce meses a 1,8 % en octubre">
      {"".join(f'<span class="rotativa-datos__barra{" rotativa-datos__barra--ultima" if i == 11 else ""}" style="--rotativa-valor: {round(v / 3.4 * 100)}%"></span>' for i, v in enumerate([3.1, 3.4, 2.9, 2.6, 2.8, 2.4, 2.2, 2.5, 2.1, 1.9, 2.0, 1.8]))}
    </div>
    <div class="rotativa-datos__leyenda"><span>nov. 2025</span><span>oct. 2026</span></div>
    <figcaption class="rotativa-datos__fuente">Fuente: datos de muestra con fines de diseño.</figcaption>
  </figure>

  {bloque("Ciencia y cultura")}
  {pieza("layout-grid__col-xs-12 layout-grid__col-sm-6 layout-grid__col-md-4", "Un estudio vincula las olas de calor con la caída del sueño profundo", "Salud", "Diez años de datos de 12.000 voluntarios.", "<b>Noa Castells</b>", "lluvia")}
  {pieza("layout-grid__col-xs-12 layout-grid__col-sm-6 layout-grid__col-md-4", "La temporada de ópera abre con una producción hecha en tres teatros", "Música", "Coproducción entre Bilbao, Sevilla y Oviedo.", "<b>Elena Vidal</b>")}
  <section class="layout-grid__col-xs-12 layout-grid__col-md-4" aria-labelledby="ranking-t">
    <h2 class="rotativa-pieza__antetitulo" id="ranking-t">Lo más leído</h2>
    <ol class="rotativa-ranking">
      <li class="rotativa-ranking__item"><a href="articulo.html">Qué cambia con la ley de vivienda: diez preguntas</a></li>
      <li class="rotativa-ranking__item"><a href="#">Aviso naranja: qué hacer si vives en zona inundable</a></li>
      <li class="rotativa-ranking__item"><a href="#">Así será el nuevo horario escolar</a></li>
      <li class="rotativa-ranking__item"><a href="#">Los trenes que llegan el lunes, línea a línea</a></li>
      <li class="rotativa-ranking__item"><a href="#">El crucigrama de hoy</a></li>
    </ol>
  </section>
</main>'''
pagina("index.html", "Rotativa · Diario independiente de información general",
       "Rotativa, diario digital de información general. Portada del 7 de noviembre de 2026.", portada)

# ─────────────── Artículo ───────────────
articulo = f'''<main id="contenido" class="layout-grid rotativa-articulo">
  <nav class="layout-grid__col-xs-12" aria-label="Breadcrumb"><ol class="atom-breadcrumb"><li class="atom-breadcrumb__item"><a class="atom-breadcrumb__link" href="index.html">Portada</a></li><li class="atom-breadcrumb__item"><a class="atom-breadcrumb__link" href="#">España</a></li><li class="atom-breadcrumb__item" aria-current="page">Vivienda</li></ol></nav>
  <header class="layout-grid__col-xs-12 layout-grid__col-lg-10 rotativa-articulo__cabecera">
    <p class="rotativa-pieza__antetitulo">Vivienda</p>
    <h1 class="rotativa-articulo__titulo">El Congreso aprueba la ley de vivienda asequible tras dos años de negociación</h1>
    <p class="rotativa-articulo__subtitulo">La norma limita la subida de los alquileres en zonas tensionadas, crea un parque público de 180.000 pisos en diez años y obliga a las comunidades a publicar sus listas de espera.</p>
    <div class="rotativa-articulo__meta"><span><b>Marta Ibarra</b> · Madrid</span><time datetime="2026-11-07T13:42+01:00">7 nov. 2026 · 13:42</time><span>Lectura: 4 min</span></div>
  </header>
  <figure class="layout-grid__col-xs-12 layout-grid__col-lg-10 rotativa-articulo__figura">
    <img class="rotativa-articulo__img" src="img/pleno.svg" alt="Ilustración abstracta de un hemiciclo con arcos concéntricos" width="1200" height="800">
    <figcaption class="rotativa-articulo__pie">El hemiciclo durante la votación final. Imagen de muestra.</figcaption>
  </figure>
  <div class="layout-grid__col-xs-12 layout-grid__col-md-8">
    <div class="rotativa-articulo__cuerpo">
      <aside class="rotativa-articulo__claves" aria-labelledby="claves-t">
        <h2 id="claves-t">Las claves</h2>
        <ul><li>Tope a la subida del alquiler en zonas tensionadas.</li><li>180.000 viviendas públicas en diez años.</li><li>Listas de espera públicas y actualizadas cada trimestre.</li></ul>
      </aside>
      <p>El pleno del Congreso aprobó este sábado la ley de vivienda asequible con 182 votos a favor, 160 en contra y 6 abstenciones. La norma, que llega tras dos años de negociación entre los grupos, entrará en vigor el día siguiente a su publicación en el boletín oficial.</p>
      <p>El texto fija tres instrumentos. El primero es un tope a la subida anual de los alquileres en las zonas que cada comunidad declare tensionadas, ligado a un índice de referencia que publicará el ministerio. El segundo, un programa de construcción y rehabilitación de vivienda pública con financiación plurianual. El tercero obliga a publicar las listas de espera de vivienda protegida, con nombres anonimizados y plazos medios.</p>
      <h2 class="rotativa-articulo__ladillo">Seis meses para declarar zonas</h2>
      <p>Las comunidades tendrán seis meses para declarar sus zonas tensionadas. Para hacerlo deberán acreditar que el alquiler medio supera el 30 % de la renta media de los hogares de la zona o que ha subido cinco puntos por encima del IPC en los cinco años anteriores.</p>
      <blockquote class="rotativa-articulo__cita"><p>«La ley no construye casas por sí sola; da reglas para que construirlas deje de ser una excepción.»</p><footer>Portavoz de la ponencia, en el debate final</footer></blockquote>
      <p>Los grupos que votaron en contra critican que el tope desincentive la oferta y anuncian recursos. Los promotores piden que el parque público se haga con colaboración privada y suelo cedido por los ayuntamientos.</p>
      <h2 class="rotativa-articulo__ladillo">Qué cambia para quien alquila</h2>
      <p>Para los contratos vigentes nada cambia hasta su renovación. Los nuevos contratos en zonas tensionadas no podrán superar el índice de referencia, y las actualizaciones anuales se calcularán sobre ese índice y no sobre el IPC general.</p>
      <p>El ministerio calcula que la medida afectará a unos 2,1 millones de hogares inquilinos, algo más de la mitad del total. Las asociaciones de inquilinos celebran el texto, aunque reclaman más inspección para que el tope se cumpla.</p>
      <div class="rotativa-articulo__etiquetas"><span class="atom-pill atom-pill--neutral">Vivienda</span><span class="atom-pill atom-pill--neutral">Congreso</span><span class="atom-pill atom-pill--neutral">Alquiler</span></div>
    </div>
  </div>
  <aside class="layout-grid__col-xs-12 layout-grid__col-md-4 rotativa-articulo__lateral rotativa-pila--filete" aria-label="Relacionadas">
    <h2 class="rotativa-pieza__antetitulo">Relacionadas</h2>
    {pieza("", "Las comunidades tendrán seis meses para declarar sus zonas tensionadas", "Las claves", "", "<b>Redacción</b>", mod="rotativa-pieza--secundaria")}
    {pieza("", "Una ley no construye casas: la gestión, sí", "Tribuna", "", "<b>Clara Montes</b>", mod="rotativa-pieza--opinion", retrato="firma-1")}
    {pieza("", "El puerto de Valencia bate su récord de mercancías en octubre", "Economía", "", "<b>Andrés Llorente</b>", "puerto", mod="rotativa-pieza--secundaria")}
  </aside>
</main>'''
pagina("articulo.html", "El Congreso aprueba la ley de vivienda asequible · Rotativa",
       "La norma limita la subida de los alquileres en zonas tensionadas y crea un parque público de 180.000 pisos.", articulo, "España")

# ─────────────── Libro de identidad ───────────────
COLORES = [
    ("Papel", "--semantic-color-bg-primary", "oklch(0.975 0.010 85)", "#faf6ef", "Fondo de página", "Tinta 16,9:1"),
    ("Papel 2", "--semantic-color-bg-secondary", "oklch(0.945 0.014 85)", "#f1ece3", "Cajas: boletín, claves", "Tinta 2 7,2:1"),
    ("Papel 3", "--semantic-color-bg-tertiary", "oklch(0.905 0.016 80)", "#e5dfd4", "Filete fino, fondo de imagen", "solo decorativo"),
    ("Tinta", "--semantic-color-text-primary", "oklch(0.20 0.012 60)", "#1a1511", "Titulares, texto, filete grueso", "16,9:1 sobre papel"),
    ("Tinta 2", "--semantic-color-text-secondary", "oklch(0.42 0.012 60)", "#524c47", "Entradillas, firmas, pies", "7,9:1"),
    ("Tinta 3", "--semantic-color-text-tertiary", "oklch(0.52 0.012 60)", "#6e6762", "Metadatos sobre papel", "5,1:1"),
    ("Bermellón", "--semantic-color-primary", "oklch(0.545 0.195 33)", "#c82e0b", "Marca, antetítulos, acción, foco", "5,1:1 · ≤ 10 % de la superficie"),
    ("Bermellón oscuro", "--semantic-color-primary-strong", "oklch(0.46 0.17 33)", "#a11e00", "Texto en acento, hover", "7,2:1"),
    ("Pizarra", "--semantic-color-secondary", "oklch(0.40 0.06 245)", "#2a4b66", "Opinión y datos secundarios", "8,5:1"),
]
NOCHE = [("Noche", "oklch(0.175 0.010 60)", "#14100c"), ("Luz", "oklch(0.93 0.010 85)", "#ebe7e0"), ("Bermellón claro", "oklch(0.72 0.15 38)", "#f27f5c"), ("Pizarra clara", "oklch(0.74 0.07 245)", "#86b0d5")]
ESCALA = [(13, "4,265", "Artículo · escritorio"), (12, "3,815", "Portada · escritorio"), (8, "2,441", "Bloque, artículo en móvil"), (7, "2,184", "Portada en móvil"),
          (5, "1,747", "Pieza · escritorio"), (3, "1,398", "Pieza en móvil, subtítulo"), (2, "1,25", "Pieza secundaria"), (1, "1,118", "Cuerpo de lectura"),
          (0, "1", "Texto de portada"), (-1, "0,894", "Antetítulo, metadatos"), (-2, "0,8", "Pies, firmas")]

def seccion(n, titulo, texto, contenido):
    return f'''<section class="layout-grid__col-xs-12 rotativa-guia__seccion" aria-labelledby="g{n}">
  <div class="rotativa-bloque__cabecera"><h2 class="rotativa-bloque__titulo" id="g{n}">{titulo}</h2><p class="rotativa-guia__numero">{n:02d}</p></div>
  <p class="rotativa-guia__texto">{texto}</p>
</section>
{contenido}'''

def muestra(nombre, token, oklch, hexa, uso, contraste, cols="layout-grid__col-xs-6 layout-grid__col-sm-4 layout-grid__col-lg-3"):
    return f'''<div class="{cols} rotativa-muestra"><span class="rotativa-muestra__chip" style="--rotativa-color: {f"var({token})" if token else oklch}"></span><b>{nombre}</b><span>{oklch}<br>{hexa}</span><span>{uso}</span><span>{contraste}</span></div>'''

def ficha(cols, titulo, cuerpo):
    return f'<div class="{cols} rotativa-ficha"><h3 class="rotativa-ficha__titulo">{titulo}</h3>{cuerpo}</div>'

F3 = "layout-grid__col-xs-12 layout-grid__col-sm-6 layout-grid__col-lg-4"
F2 = "layout-grid__col-xs-12 layout-grid__col-md-6"
filas_escala = "".join(
    f'<div class="rotativa-escala__paso"><span class="rotativa-escala__valor">paso {n}<br>{rem} rem</span>'
    f'<span class="rotativa-escala__muestra" style="--rotativa-tam: {rem.replace(",", ".")}rem; --rotativa-peso: {800 if n >= 2 else 400}">{uso}</span></div>'
    for n, rem, uso in ESCALA)
tabla_reticula = '''<div class="atom-table__container atom-table--resp" role="region" aria-label="Transformación de la retícula por ancho" tabindex="0"><table class="atom-table atom-table--primary">
<thead><tr><th class="atom-table__th" scope="col">Ancho</th><th class="atom-table__th" scope="col">Margen</th><th class="atom-table__th" scope="col">Gutter</th><th class="atom-table__th" scope="col">Columna / gutter</th><th class="atom-table__th" scope="col">Estructura</th></tr></thead>
<tbody>
<tr><td class="atom-table__td">320 px</td><td class="atom-table__td">18</td><td class="atom-table__td">18</td><td class="atom-table__td">1,8 (6 en uso)</td><td class="atom-table__td">Una columna; todo a 12</td></tr>
<tr><td class="atom-table__td">768 px</td><td class="atom-table__td">38</td><td class="atom-table__td">20</td><td class="atom-table__td">1,9</td><td class="atom-table__td">Piezas y opinión a 2 (6 + 6)</td></tr>
<tr><td class="atom-table__td">1024 px</td><td class="atom-table__td">51</td><td class="atom-table__td">22</td><td class="atom-table__td">2,6</td><td class="atom-table__td">Principal 8 + lateral 4 (2:1); ciencia 4 + 4 + ranking 4</td></tr>
<tr><td class="atom-table__td">1280 px</td><td class="atom-table__td">64</td><td class="atom-table__td">23</td><td class="atom-table__td">3,2</td><td class="atom-table__td">Piezas y opinión a 4 (3 + 3 + 3 + 3)</td></tr>
<tr><td class="atom-table__td">1440 px y más</td><td class="atom-table__td">72</td><td class="atom-table__td">24</td><td class="atom-table__td">3,6</td><td class="atom-table__td">Tope de 90 rem: 1296 de contenido</td></tr>
</tbody></table></div>'''

guia = f'''<main id="contenido" class="layout-grid">
  <header class="layout-grid__col-xs-12 layout-grid__col-lg-10 rotativa-articulo__cabecera">
    <p class="rotativa-pieza__antetitulo">Libro de identidad · versión 0.1</p>
    <h1 class="rotativa-articulo__titulo">Rotativa: papel, tinta y un corte a 14°</h1>
    <p class="rotativa-articulo__subtitulo">Un diario generalista que se lee primero y se reconoce después. Una sola familia, tres tintas y una retícula que se deriva de la letra.</p>
  </header>

  {seccion(1, "Marca", "El símbolo es el cilindro de la rotativa atravesado por la banda de papel. La banda mide un octavo del diámetro y entra a 14°, el mismo ángulo con el que Galerada corta sus terminales: la marca sale de la letra, no al revés.",
  f"""<div class="layout-grid__col-xs-12 layout-grid__col-md-8 rotativa-guia__lienzo">{marca()}</div>
  <div class="layout-grid__col-xs-12 layout-grid__col-md-4 rotativa-guia__lienzo rotativa-guia__lienzo--inverso">{marca()}</div>
  {ficha(F3, "Construcción", "<ul><li>Disco de diámetro D, bermellón.</li><li>Banda de papel de alto D/8, centrada, a −14°.</li><li>Palabra en Galerada 800, tracking −0,035 em; el disco mide 0,62 em y se separa 0,22 em.</li></ul>")}
  {ficha(F3, "Área de respeto y mínimos", "<ul><li>Respeto: la altura de la x del logotipo en todo el contorno.</li><li>Logotipo mínimo: 20 px de alto de letra (paso 2).</li><li>Símbolo solo: 16 px; por debajo, disco sin banda.</li></ul>")}
  {ficha(F3, "Usos incorrectos", "<ul><li>No girar la banda a otro ángulo ni cambiar su grosor.</li><li>No cambiar de familia ni de peso.</li><li>No poner el disco en tinta sobre fondo bermellón.</li></ul>")}""")}

  {seccion(2, "Color", "Tres tintas de imprenta: papel cálido, tinta casi negra y un bermellón de tinta plana. La pizarra queda para la opinión y los datos. El bermellón no pasa del 10 % de la superficie de una pantalla: si todo es urgente, nada lo es.",
  "".join(muestra(*c) for c in COLORES) + "".join(muestra(n, None, o, h, "Modo oscuro", "AA o más", "layout-grid__col-xs-6 layout-grid__col-sm-3") for n, o, h in NOCHE))}

  {seccion(3, "Tipografía", "Galerada en toda la marca, sin segunda familia: el contraste lo hacen el peso (400 a 800) y la talla óptica, que el navegador ajusta sola (opsz 8 por debajo de 12 px). Escala de medios pasos de tercera mayor: 16 · 1,25<sup>n/2</sup>; el cuerpo de lectura cae justo en el paso 1 (17,9 px).",
  f"""<div class="layout-grid__col-xs-12 rotativa-pesos"><span style="font-weight:400">Regular 400</span><span style="font-weight:500">Medium 500</span><span style="font-weight:700">Bold 700</span><span style="font-weight:800">ExtraBold 800</span></div>
  <div class="layout-grid__col-xs-12 layout-grid__col-lg-8 rotativa-escala">{filas_escala}</div>
  {ficha("layout-grid__col-xs-12 layout-grid__col-lg-4", "Reglas", "<ul><li>Titulares en 800 con tracking −0,02 em; interlineado 1,125 (≥ 1,119, el mínimo sin choque de acentos en español medido en la fuente).</li><li>Texto de portada 16/24; lectura 17,9/27,8.</li><li>Antetítulo en Bold y bermellón, nunca en mayúsculas.</li><li>Versalitas simuladas solo en rótulos de servicio (mayúsculas a 0,8 rem, +0,08 em).</li><li>Medida de lectura: 32,093 em. Previsto: 69 caracteres de media; medido en Chromium: 71,3 de media y 78 como máximo (ninguna línea de más de 80).</li><li>En móvil el cuerpo baja del paso 1 al 0 para no quedarse por debajo de 45 caracteres (45,8 medidos a 375 px).</li></ul>")}""")}

  {seccion(4, "Retícula", "Doce columnas de SYX (layout-grid) con margen y gutter continuos: se han igualado sus cinco escalones a una sola función clamp() derivada de Galerada con gridcalc. Ninguna pista encoge cuando la ventana crece; los cortes solo cambian cuántas columnas usa cada pieza.",
  f"""<figure class="layout-grid__col-xs-12 layout-grid__col-md-9 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/reticula-1440.svg" alt="Diagrama de la retícula a 1440 px: 12 columnas, margen 72, gutter 24 y líneas base cada 24" width="1440" height="900" loading="lazy"><figcaption class="rotativa-articulo__pie">1440 px · 12 columnas de 86 · gutter 24 · margen 72 · base 24 (gridcalc svg)</figcaption></figure>
  <figure class="layout-grid__col-xs-6 layout-grid__col-md-3 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/reticula-375.svg" alt="Diagrama de la retícula a 375 px" width="375" height="700" loading="lazy"><figcaption class="rotativa-articulo__pie">375 px · gutter 18 · margen 19 · se usan 6 de 12 columnas</figcaption></figure>
  <div class="layout-grid__col-xs-12 rotativa-desborde">{tabla_reticula}</div>
  {ficha(F2, "Derivación (gridcalc)", "<ul><li><code>font</code>: Galerada v0.5, sha1 3899c17b86, char_em 0,4401 (es, con kerning), line box 0,975/0,275 igual en todas las plataformas.</li><li><code>compose --use scanning --body 16</code>: u 24, gutter clamp(1,125 rem, 1 rem + 0,5556 vw, 1,5 rem), margen clamp(1,125 rem, 5 vw, 4,5 rem).</li><li><code>compose --use reading --body 18</code>: interlineado 1,556, medida 32,093 em.</li><li><code>scale --ratio 1.118</code> y <code>clamp</code> para cada titular fluido.</li></ul>")}
  {ficha(F2, "Validación (crítica del sistema de grid)", "<ul><li>Duras: C1 ✓ · C2 ✓ (sin scroll de 320 a 1680 px) · C3 ✓ · C4 ✓ · C5 ✓ (71,3 / máx. 78) · C6 ✓ (1,93 desde 768; 6 columnas en uso por debajo) · C7 ✓ (0 objetivos &lt; 24 px) · C8–C9 no aplican (pantalla) · C10 ✓ · C11 ✓ · C12 ✓ (rlh) · C13 ✓ (sha1 3899c17b86; aviso abierto: falta ß, que no afecta al español).</li><li>Calidad: Q1 2 · Q2 2 · Q3 2 · Q4 2 · Q5 2 (caída máxima de pista 0,00 %) · Q6 2 · Q7 2 · Q8 1 (sin versión impresa) = 15/16.</li></ul>")}
  {ficha(F2, "Proporciones y ruptura", "<ul><li>Principal y lateral 8 : 4 = 2 : 1 exacto en doce columnas.</li><li>Composición 3 + 4: tercios en 1024 px, cuartos desde 1280 px, cuando la columna ya da 252 px de pieza.</li><li>Una sola ruptura: la cita del artículo sale de la medida (22 em) y se ancla al borde izquierdo de la columna de texto.</li><li>Vertical en líneas de la raíz (rlh): todo es múltiplo de u/2.</li></ul>")}""")}

  {seccion(5, "Forma, profundidad, movimiento y estado", "Lo que no es letra ni color también es marca. Rotativa no usa sombras ni esquinas redondas: separa con filetes, como una página impresa.",
  ficha(F3, "Forma", "<ul><li>Radio 0 en todo, salvo retratos y botón redondo.</li><li>Filete fino de 1 px entre piezas; grueso de 3 px sobre cada bloque y bajo la cabecera.</li></ul>")
  + ficha(F3, "Profundidad", "<ul><li>Sin sombras (todas las <code>--semantic-shadow-*</code> a none).</li><li>Elevación por fondo: papel → papel 2.</li></ul>")
  + ficha(F3, "Movimiento", '<p>Corto y sin rebote: 120 ms para estado, 200 ms para desplazamiento, curva cubic-bezier(0.2, 0, 0, 1). Con movimiento reducido, nada se mueve.</p><span class="rotativa-demo-mov" aria-hidden="true"></span>')
  + ficha(F3, "Estado", "<ul><li>Foco: anillo bermellón de 2 px separado 2 px.</li><li>Hover en enlaces: subrayado de 1 px a 0,18 em.</li><li>Sección actual: filete inferior de 3 px en bermellón.</li></ul>")
  + ficha(F3, "Modo oscuro", "<p>Noche cálida en vez de negro puro; el bermellón sube a L 0,72 para mantener 7,2 : 1. Sigue al sistema y se puede fijar con el botón de la luna.</p>")
  + ficha(F3, "Accesibilidad", "<ul><li>Todo el texto cumple AA; el cuerpo, AAA.</li><li>Orden visual igual al del DOM; salto al contenido.</li><li>Reflujo sin scroll horizontal a 320 px.</li></ul>"))}

  {seccion(6, "Voz e imagen", "Rotativa informa antes de opinar. La imagen acompaña; no grita.",
  ficha(F2, "Voz", "<ul><li>Titulares de 12 palabras como máximo, en activa, con sujeto y verbo.</li><li>Sin adjetivos de valor en información; la opinión va siempre rotulada (Tribuna, Columna, Análisis).</li><li>Cifras con su fuente y su fecha.</li></ul>")
  + ficha(F2, "Imagen", "<ul><li>Fotografía en proporción 3 : 2; apertura de artículo en 16 : 9.</li><li>Ilustración geométrica en tinta, papel y pizarra, con un único acento bermellón y cortes a 14°.</li><li>Las imágenes de esta maqueta son de muestra.</li></ul>")
  + '<figure class="layout-grid__col-xs-6 layout-grid__col-md-3 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/tren.svg" alt="" width="1200" height="800" loading="lazy"></figure>'
  + '<figure class="layout-grid__col-xs-6 layout-grid__col-md-3 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/satelite.svg" alt="" width="1200" height="800" loading="lazy"></figure>'
  + '<figure class="layout-grid__col-xs-6 layout-grid__col-md-3 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/aulas.svg" alt="" width="1200" height="800" loading="lazy"></figure>'
  + '<figure class="layout-grid__col-xs-6 layout-grid__col-md-3 rotativa-articulo__figura"><img class="rotativa-guia__img" src="img/museo.svg" alt="" width="1200" height="800" loading="lazy"></figure>')}

  {seccion(7, "Aplicaciones", "La misma regla en cada soporte: el disco, la banda a 14° y Galerada.",
  f"""<div class="layout-grid__col-xs-12 layout-grid__col-md-6"><div class="rotativa-tarjeta-social"><span class="rotativa-marca rotativa-marca--compacta"><img class="rotativa-marca__simbolo" src="img/simbolo.svg" alt="" width="64" height="64">Rotativa</span><p class="rotativa-tarjeta-social__titulo">El Congreso aprueba la ley de vivienda asequible</p></div><p class="rotativa-articulo__pie">Tarjeta para redes · 1200 × 630</p></div>
  <div class="layout-grid__col-xs-12 layout-grid__col-md-6 rotativa-boletin"><span class="rotativa-marca rotativa-marca--compacta"><img class="rotativa-marca__simbolo" src="img/simbolo.svg" alt="" width="64" height="64">Rotativa</span><p class="rotativa-boletin__titulo">La primera · sábado 7 de noviembre</p><p class="rotativa-boletin__texto">Cabecera del boletín de las 7:00: logotipo compacto, filete bermellón y fecha.</p></div>
  <div class="layout-grid__col-xs-12 rotativa-favicons"><img src="img/simbolo.svg" alt="Favicon a 64 px" width="64" height="64"><img src="img/simbolo.svg" alt="Favicon a 32 px" width="32" height="32"><img src="img/simbolo.svg" alt="Favicon a 16 px" width="16" height="16"><img src="img/simbolo-tinta.svg" alt="Símbolo en tinta a 64 px" width="64" height="64"></div>""")}
</main>'''
pagina("identidad.html", "Identidad visual · Rotativa", "Libro de identidad de Rotativa: marca, color, tipografía Galerada, retícula, forma, movimiento, voz e imagen.", guia, "", hojas=("rotativa-guia",))
