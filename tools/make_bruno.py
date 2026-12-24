# Genera bruno/index.html a partir de index.html:
# catálogo temporal solo con Promoción y con Bruno como asesor fijo.
# Uso: python3 tools/make_bruno.py  (desde la carpeta del repo)
import re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
h = (root / 'index.html').read_text(encoding='utf-8')

def rep(old, new, count=1):
    global h
    assert h.count(old) >= 1, old[:80]
    h = h.replace(old, new, count)

# Las rutas (fotos, productos.json) apuntan a la raíz del sitio.
rep('<head>', '<head>\n<base href="../">')
rep('<title>Gufo · Catálogo para ópticas</title>', '<title>Gufo · Promoción</title>')

# Sin elegir asesor: al ingresar, el pedido va siempre a Bruno.
rep("$('fIn').onsubmit=e=>{",
    "$('fIn').onsubmit=e=>{e.preventDefault();const d=new Date(),p2=n=>String(n).padStart(2,'0');"
    "S.user={optica:$('inOpt').value.trim(),email:$('inMail').value.trim(),seller:'Bruno'};"
    "reg({tipo:'ingreso',optica:S.user.optica,email:S.user.email,asesor:'Bruno'});"
    "$('fIn').reset();S.mode='apr';S.page='cat';show();scrollTo(0,0)};\n$('fIn').onsubmitOrig=e=>{")
rep('<button class="btn" type="submit">Continuar</button>', '<button class="btn" type="submit">Ingresar al catálogo</button>')
rep('<label id="selRow">', '<label id="selRow" hidden>')
rep('#selRow{display:flex;', '#selRow[hidden]{display:none}#selRow{display:flex;')

# Guardado separado del catálogo general.
h = h.replace("localStorage.getItem('gufo-cat')", "localStorage.getItem('gufo-cat-bruno')")
h = h.replace("localStorage.setItem('gufo-cat',", "localStorage.setItem('gufo-cat-bruno',")

# Solo colores en Promoción; sin Nueva Temporada ni la pestaña Promoción (todo es promo).
rep("const LINES={todos:'Todos',sel:'Nueva Temporada',", "const LINES={todos:'Todos',")
rep(",kids:'Kids',promo:'Promoción'};", ",kids:'Kids'};")
rep("tr:'TR90',","")
rep("sol:'Sol',","")
rep("x.pp&&S.line==='todos'","false")
rep("fetch('productos.json').then(r=>r.json()).then(d=>{P=d;",
    "fetch('productos.json').then(r=>r.json()).then(d=>{P=d.map(p=>({...p,col:p.col.filter(c=>c.pp)})).filter(p=>p.col.length);")
rep("$('promoNote').hidden=S.line!=='promo';","$('promoNote').hidden=false;")
rep('<h1>Catálogo exclusivo para ópticas</h1>', '<h1>Promoción para ópticas</h1>')

# Qué incluye: en promo va solo estuche de plástico; se oculta la sección de Nueva Temporada.
h = re.sub(r'  <section class="b"><div class="wrap">\n    <h2>Qué incluye cada armazón</h2>.*?</div></section>\n', '', h, count=1, flags=re.S)
rep('Qué incluye cada armazón y condiciones', 'Condiciones')

h = h.replace('<meta property="og:url" content="https://gufogafas-ui.github.io/gufo-catalogo/">', '<meta property="og:url" content="https://gufogafas-ui.github.io/gufo-catalogo/bruno/">')
h = h.replace('content="Armazones Gufo: Nueva Temporada y Promoción.', 'content="Armazones Gufo en Promoción.')
h = h.replace('<link rel="manifest" href="manifest.json">', '')
h = h.replace('<button data-fl="sel">Nueva Temporada</button>', '').replace('<button data-fa="ab-incluye">Qué incluye cada armazón</button>', '')
out = root / 'bruno'
out.mkdir(exist_ok=True)
(out / 'index.html').write_text(h, encoding='utf-8')
print('ok', out / 'index.html')
