# Rotativa — periódico digital sobre SYX con Galerada

Maqueta de un diario generalista (nombre provisional) con identidad visual completa:

- `index.html` — portada
- `articulo.html` — página de noticia
- `identidad.html` — libro de identidad (marca, color, tipografía, retícula, forma, movimiento, voz, imagen, aplicaciones)

Se abre directamente en el navegador (sin servidor ni compilación).

## Piezas

| Pieza | Origen |
|---|---|
| `css/syx.css` | SYX 5.1.0, tema `example-01` compilado (sin tocar) |
| `scss/` | Fuente de la identidad (ver *Arquitectura SCSS*) |
| `css/rotativa.css` · `css/rotativa-guia.css` | Compilados desde `scss/` con `npm run css` (no se editan a mano) |
| `fonts/galerada.woff2` | Galerada v0.5, variable (wght 400–800, opsz 8–16) |
| `img/` | Símbolo, diagramas de retícula (`gridcalc svg`) e imágenes de muestra generadas |
| `herramientas/` | `construir.py` (genera las páginas), `ilustraciones.py`, `contraste.py`, `verificar_reticula.py`, `capturas.py` |

## Arquitectura SCSS

```
scss/
├── rotativa.scss            entrada del periódico  → css/rotativa.css
├── rotativa-guia.scss       entrada del libro      → css/rotativa-guia.css (solo identidad.html)
├── _capas.scss              orden de capas de SYX; se usa el primero para que salga la primera línea
│
├── ajustes/                 NO EMITE CSS — los datos y la matemática
│   ├── _medidas.scss        números de gridcalc: raíz, razón √1,25, u, medidas, cadena, rangos
│   ├── _funciones.scss      rem(), paso(n), fluido(min, max, vmin, vmax), fluido-pasos(), fluido-par()
│   ├── _paleta.scss         tintas OKLCH y mapas rol → tinta ($claro, $oscuro)
│   └── _mixins.scss         roles($mapa), raiz-oscura
│
├── fundamentos/             FUERA DE CAPA — :root y @font-face (ganan a los tokens de SYX)
│   ├── _letra.scss          Galerada + respaldo con size-adjust
│   ├── _identidad.scss      los 7 ejes sobre --semantic-*: color, tipo, forma, elevación, movimiento, estado
│   ├── _reticula.scss       --layout-gap/pad-1…5 = un solo clamp() (retícula continua)
│   └── _tokens.scss         --rotativa-*: lo único que leen los componentes
│
├── base/                    @layer syx.app
│   └── _pagina.scss         documento de prensa, enlaces, salto al contenido
│
├── componentes/             @layer syx.app — un bloque rotativa-* por archivo
│   ├── _cabecera  _marca  _secciones  _ultima
│   ├── _pieza  _bloque  _pila  _ranking  _datos  _boletin
│   └── _articulo  _pie
│
└── guia/                    @layer syx.app — solo el libro de identidad
    └── _guia.scss
```

**Flujo de tokens (una dirección):** `ajustes/` (datos) → `--semantic-*` / `--layout-*` de SYX (fundamentos) → `--rotativa-*` (tokens) → reglas de `componentes/`.

**Reglas de la arquitectura**

1. De SYX solo se importan los mixins: `@use 'syx-design-system/scss/abstracts/mixins/mixins' as syx;` (importar `scss/abstracts` entero reemitiría sus tokens). Se usan `breakpoint()`, `absolute()`/`relative()`, `transition()` y `focus-ring()`.
2. Un color literal solo puede estar en `ajustes/_paleta.scss` y solo sale como valor de un token de SYX que ya existe. El modo claro y el oscuro son dos mapas del mismo rol: no se repite ningún valor.
3. Ningún número va suelto en un componente: los tamaños salen de `paso(n)` o de `fluido…()`, y las medidas, de `_medidas.scss`, con el comando de gridcalc que los dio al lado. Cambiar la razón o la raíz recalcula la escala entera.
4. Cada componente vive en `@layer syx.app`, empieza con su línea `syx-reuse:` y solo pinta clases `rotativa-*`. Sobre SYX solo se escriben tokens de componente en un contenedor propio (p. ej. `--component-pill-border-radius` en `__etiquetas`).
5. Los cortes (`breakpoint(phablet)`, `breakpoint(laptop)`) van dentro de su componente y solo cambian la estructura, nunca un tamaño (ley L3 de la skill de grid).
6. La guía se compila aparte: el periódico no carga lo que solo usa el libro de identidad.

## Reglas que se han seguido

- **SYX como fuente de verdad** (CONSUMING.md): clases y tokens solo del vocabulario; componentes propios con prefijo `rotativa-` y su línea `syx-reuse:`; ninguna regla pinta una clase de SYX. `npm run scan` → 0 hallazgos.
- **Retícula derivada** con la skill de grid (`gridcalc.py font / compose / scale / clamp / svg`) desde el archivo de Galerada. Los cinco escalones de margen y gutter de `layout-grid` se igualan a una sola función `clamp()`: la pista nunca encoge al ensanchar la ventana (medido de 320 a 1680 px).
- **Contraste** WCAG calculado en OKLCH → sRGB (`herramientas/contraste.py`): todo el texto AA; el cuerpo, AAA.

## Regenerar

```bash
npm install                                   # sass y syx-design-system
npm run css                                   # scss/ → css/
npm run css:vigilar                           # lo mismo, en cada cambio
npm run paginas                               # herramientas/construir.py → *.html
npm run scan                                  # syx-scan sobre HTML, SCSS y JS (falla con hallazgos medios)
python3 herramientas/verificar_reticula.py    # medida real, continuidad, objetivos (Playwright + Chrome)
```

Contenido de muestra: noticias, firmas e imágenes ficticias.

## Licencia

El código es [MIT](LICENSE). La fuente **Galerada** no: es una letra propia de José Luis Pizarro con todos los derechos reservados (ver [`NOTICE`](NOTICE)).
