# Genera las páginas y estilos. Uso: python construir.py
import random
random.seed(7)

# Edita aquí tus libros: (título, color)
LIBROS = [(f"Libro {i+1}", c) for i, c in enumerate(
 ["#8c3b4a","#2f6f73","#b07d2b","#4b4e9b","#3f7a4a","#9a4f2a","#6d3f7f","#2b5d91","#7a7032","#a03f6b"])]
# posición x%, y%, desplazamiento x px, y px
MOV = [(6,4,70,40),(68,7,-80,30),(37,17,20,-60),(8,30,90,-20),(66,32,-60,70),
       (35,45,-90,-30),(5,58,60,-70),(68,57,-70,-50),(30,72,80,20),(62,77,-30,-90)]

ICONOS = {
 "atras":'<path d="M19 12H5m6-6-6 6 6 6"/>',
 "Inicio":'<path d="M4 11 12 4l8 7v9H4zM10 20v-5h4v5"/>',
 "Notas":'<path d="M17 11V4H5v16h6M8 8h6M8 12h4M13 20l1-4 5-5 2 2-5 5z"/>',
 "Mapa":'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "Brocha":'<path d="M20 4 11 13m-3 1c-2 0-3 1.500-3 3 0 1-1 2-2 2 1 1.500 6 2 8-1 1-2-1-4-3-4z"/>',
 "Carrito":'<path d="M3 4h3l2 11h10l2-8H7"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
}
def icono(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONOS[n]}</svg>'

def pagina(titulo, cuerpo):
    nav = f'<a class="btn" href="index.html" aria-label="Inicio">{icono("Inicio")}</a>' + "".join(
        f'<span class="btn" title="{n} (próximamente)">{icono(n)}</span>' for n in ["Notas","Mapa","Carrito"])
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title><script>try{{document.documentElement.dataset.tema=localStorage.getItem("tema")||""}}catch(e){{}}</script><link rel="stylesheet" href="estilos.css"></head>
<body><div class="app">
<header><h1 class="marca">BooClick</h1></header>
<main class="cielo"><div class="via"></div>
<button class="btn brocha" type="button" aria-label="Cambiar entre modo oscuro y papel viejo">{icono("Brocha")}</button>
<div class="estrellas e1"></div><div class="estrellas e2"></div><div class="estrellas e3"></div><div class="fugaz"></div>
{cuerpo}
</main>
<nav>{nav}</nav>
</div><script src="app.js"></script></body></html>'''

def estrellas(n):
    return ",".join(f"{random.randint(-240,240)}px {random.randint(-420,420)}px {random.choice(['#fff','#cdd9ff','#ffe9cf','#8fa0d8'])}" for _ in range(n))

css = '''*{box-sizing:border-box;margin:0;padding:0;border-radius:0}
body{background:#efecf2;min-height:100dvh;display:grid;place-items:center;font-family:Georgia,serif;color:#dce6f7}
.app{width:min(100%,400px);height:min(100dvh,820px);background:#141824;display:flex;flex-direction:column;border:2px solid #4a536b;overflow:hidden}
header{display:flex;justify-content:space-between;align-items:center;padding:28px 30px 20px}
nav{display:flex;justify-content:space-between;padding:22px 30px;background:#232a3b;border-top:2px solid #4a536b}
.btn{width:40px;height:40px;display:grid;place-items:center;border:2px solid #9aa5bd;color:#dce6f7}
a.btn:hover,a.btn:focus-visible{background:#dce6f7;color:#141824}
svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.6}
.avatar{width:40px;height:40px;background:#dce6f7}
.cielo{flex:1;position:relative;overflow:hidden;border-top:1px solid #fff;perspective:500px;transform-style:preserve-3d;background:linear-gradient(#030308,#111530 55%,#222038)}
.via{position:absolute;inset:-20%;background:radial-gradient(ellipse 55% 9% at 60% 72%,#b9a5b455,transparent 70%),radial-gradient(ellipse 30% 6% at 45% 80%,#8f9bd044,transparent 70%);transform:rotate(-35deg)}
.estrellas{position:absolute;left:50%;top:50%;width:1px;height:1px;animation:volar 18s linear infinite}
.e2{animation-delay:-6s}.e3{animation-delay:-12s}
@keyframes volar{from{transform:translateZ(-500px) rotate(0);opacity:0}25%,75%{opacity:1}to{transform:translateZ(320px) rotate(12deg);opacity:0}}
.fugaz{position:absolute;top:18%;left:55%;width:2px;height:70px;background:linear-gradient(transparent,#fff);opacity:0;animation:fugaz 7s ease-in infinite}
@keyframes fugaz{0%,80%{transform:rotate(-18deg);opacity:0}84%{opacity:1}92%,100%{transform:rotate(-18deg) translateY(220px);opacity:0}}
.libro{position:absolute;z-index:2;width:62px;height:90px;display:grid;place-items:center;color:#fff;text-decoration:none;font-size:14px;text-align:center;background:var(--c);border-left:6px solid #0006;border-radius:3px 7px 7px 3px;box-shadow:4px 4px 0 #d9d3c3,5px 5px 16px #0008}
.libro:hover,.libro:focus-visible{outline:2px solid #fff;outline-offset:8px}
.detalle{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;padding:30px;text-align:center}
.portada{width:170px;height:250px;display:grid;place-items:center;font-size:30px;background:var(--c);border-left:14px solid #0006;box-shadow:10px 10px 0 #d9d3c3,0 20px 40px #000c;animation:girar 7s ease-in-out infinite alternate}
@keyframes girar{from{transform:rotateY(-22deg)}to{transform:rotateY(22deg)}}
.detalle p{line-height:1.6;max-width:30ch}
@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important;animation-delay:-5s!important}}
'''
css += '\n.app{border-radius:28px}\nheader{justify-content:center;padding:22px}\n.marca{font-size:28px;font-weight:400;letter-spacing:.02em}\n.cielo{border-radius:20px 20px 0 0}\nnav{border-radius:20px 20px 0 0;margin-top:-18px;position:relative;z-index:3}\n.cielo{padding-bottom:18px}\n.btn{border-radius:12px}\n.portada{border-radius:4px 12px 12px 4px}\n.brocha{position:absolute;top:14px;right:14px;z-index:5;background:#141824cc;cursor:pointer}\n[data-tema=papel] body{background:#cdbb95;color:#3d2b1a}\n[data-tema=papel] .app{background:#d9c49a;border-color:#8a6d47}\n[data-tema=papel] nav{background:#cbb184;border-color:#8a6d47}\n[data-tema=papel] .btn{border-color:#5a4028;color:#3d2b1a}\n[data-tema=papel] a.btn:hover,[data-tema=papel] .btn:focus-visible{background:#5a4028;color:#f1e3c2}\n[data-tema=papel] .brocha{background:#f1e3c2}\n[data-tema=papel] .cielo{border-color:#8a6d47;background:radial-gradient(circle at 80% 22%,#a9835033,transparent 28%),radial-gradient(circle at 15% 75%,#8c673a40,transparent 35%),radial-gradient(ellipse at center,#f3e6c6 40%,#cfb27c)}\n[data-tema=papel] .estrellas{filter:brightness(.35) sepia(1)}\n[data-tema=papel] .via{opacity:.25;filter:brightness(.4) sepia(1)}\n[data-tema=papel] .fugaz{display:none}\n[data-tema=papel] .libro,[data-tema=papel] .portada{filter:sepia(.45);box-shadow:4px 4px 0 #f6ecd2,5px 6px 14px #5a402866}\n'
for i,n in enumerate([170,110,70],1):
    s = i
    css += f".e{i}::after{{content:'';position:absolute;width:{s}px;height:{s}px;box-shadow:{estrellas(n)}}}\n"
open("estilos.css","w").write(css)

libros = ""
for i,((t,c),(px,py,dx,dy)) in enumerate(zip(LIBROS,MOV),1):
    libros += f'<a class="libro" href="libro{i}.html" style="left:{px}%;top:{py}%;--c:{c}">{t}</a>\n'
    detalle = f'<section class="detalle" style="--c:{c}"><div class="portada">{t}</div><h1>{t}</h1><p>Aquí va la sinopsis de {t.lower()}: autor, año y de qué trata.</p></section>'
    open(f"libro{i}.html","w",encoding="utf-8").write(pagina(t,detalle))
open("index.html","w",encoding="utf-8").write(pagina("Biblioteca estelar",libros))
