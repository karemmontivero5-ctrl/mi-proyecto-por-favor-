# -*- coding: utf-8 -*-
"""Genera ebook/pdf/salida/principal.html; luego pdf.js lo convierte a PDF (A5)."""
import html, os, re, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import contenido_principal as C

OUT = os.path.join(os.path.dirname(__file__), "salida")
os.makedirs(OUT, exist_ok=True)

def md(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

def ps(lst):
    return "".join(f"<p>{md(p)}</p>" for p in lst or [])

def ps_drop(lst):
    if not lst: return ""
    return f'<p class="drop">{md(lst[0])}</p>' + ps(lst[1:])

def ul(lst, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{md(i)}</li>" for i in lst) + "</ul>" if lst else ""

EMBLEMA = """<svg class="emblema" viewBox="0 0 120 90" fill="none" stroke="url(#oro)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
<defs><linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A9823C"/><stop offset=".5" stop-color="#EBD196"/><stop offset="1" stop-color="#B88E45"/></linearGradient></defs>
<path d="M30 44a30 30 0 0 1 60 0"/><path d="M60 6v-5M36 16l-4-4M84 16l4-4M24 32l-5-2M96 32l5-2"/>
<path d="M14 84h22V72h18V60h18V48h20"/><path d="M8 84h104"/>
<path d="M25 72c0-6 3-10 9-11M25 72c0-6-3-10-9-11M25 72v12"/></svg>"""

HOJA = '<svg class="hoja" viewBox="0 0 26 18"><path d="M13 17C13 10 8 5 2 4c0 6 5 11 11 13zm0 0c0-7 5-12 11-13 0 6-5 11-11 13zm0 0V7" fill="none" stroke="#C9A35B" stroke-width="1.4"/></svg>'

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Cinzel:wght@500;600;700&family=Montserrat:wght@400;500;600;700&display=swap');
:root{--verde:#0E2818;--verde2:#1E4D32;--oro:#C9A35B;--oro-osc:#9A7432;--crema:#F2EADB;--crema2:#FAF6EE;--tx:#1E2B22;--mut:#5F675F}
@page{size:148mm 210mm;margin:17mm 15mm 19mm;
  @bottom-center{content:counter(page);font-family:'Montserrat',sans-serif;font-size:7.5pt;color:#9A7432}
  @top-center{content:'UN DÍA A LA VEZ';font-family:'Cinzel',serif;font-size:6.5pt;letter-spacing:.3em;color:#B9A47A}}
@page full{margin:0;@bottom-center{content:none}@top-center{content:none}}
@page:first{@bottom-center{content:none}@top-center{content:none}}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact;font-variant-numeric:lining-nums}
body{font-family:'Montserrat',sans-serif;font-size:9.8pt;line-height:1.66;color:var(--tx)}
.full{page:full;width:148mm;height:210mm;position:relative;overflow:hidden;break-after:page;
  background:var(--verde);color:var(--crema);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:18mm}
.full::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(255,255,255,.02) 0 1px,transparent 1px 3px),radial-gradient(ellipse at 50% 30%,rgba(230,203,142,.14),transparent 65%)}
.full>*{position:relative}
.marco{position:absolute;inset:9mm;border:1px solid rgba(201,163,91,.7)}
.marco::after{content:'';position:absolute;inset:2.2mm;border:.5px solid rgba(201,163,91,.45)}
.oro{color:#DDBE7E}
.caps{font-family:'Cinzel',serif;letter-spacing:.3em;text-transform:uppercase}
.emblema{width:46mm;margin:0 auto 9mm}
.tapa h1{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:42pt;line-height:1;letter-spacing:.04em;text-transform:uppercase}
.tapa .sub{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:17pt;margin-top:4mm}
.tapa .lema{font-size:8.6pt;letter-spacing:.06em;color:rgba(242,234,219,.8);margin-top:7mm}
.tapa .marca{position:absolute;bottom:17mm;left:0;right:0;font-size:9pt;color:var(--oro)}
.orn{display:flex;align-items:center;justify-content:center;gap:3mm;margin:5mm auto;width:60mm}
.orn::before,.orn::after{content:'';flex:1;height:.6px;background:var(--oro)}
.hoja{width:7mm;height:5mm}
.divisor .num{font-size:10pt;color:var(--oro)}
.divisor h2{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:30pt;line-height:1.05;margin-top:3mm;color:var(--crema)}
.divisor .lema{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:14pt;color:var(--oro)}
.sec{break-before:page}
.num-cap{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:40pt;line-height:.9;color:#D9BE85}
.linea{height:.7px;width:22mm;background:var(--oro);margin:2.5mm 0 2mm}
.drop::first-letter{font-family:'Cormorant Garamond',serif;font-weight:700;float:left;font-size:30pt;line-height:.82;margin:1.2mm 1.6mm 0 0;color:var(--oro-osc)}
.fin-cap{text-align:center;margin-top:4mm}
.kicker{font-family:'Cinzel',serif;font-size:7.6pt;letter-spacing:.28em;text-transform:uppercase;color:var(--oro-osc)}
h2.t{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:23pt;line-height:1.05;color:var(--verde);margin:1.5mm 0 4mm}
p{margin-bottom:2.6mm;text-align:left;hyphens:auto}
strong{color:var(--verde);font-weight:700}
ul{margin:1mm 0 3mm 0;padding-left:0;list-style:none}
li{position:relative;padding-left:5mm;margin-bottom:1.6mm}
li::before{content:'';position:absolute;left:.5mm;top:2.1mm;width:1.8mm;height:1.8mm;border-radius:50%;background:var(--oro)}
.frase{border:1px solid var(--oro);border-left:3px solid var(--oro);background:var(--crema2);border-radius:2mm;padding:3mm 4mm;margin:0 0 4.5mm;break-inside:avoid}
.frase .kicker{font-size:6.8pt}
.frase .q{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:14pt;line-height:1.25;color:var(--verde);margin-top:1mm}
.bloque{margin:3mm 0;break-inside:avoid}
.bloque h4{font-family:'Cinzel',serif;font-size:8pt;letter-spacing:.16em;color:var(--verde);margin-bottom:1.5mm;border-bottom:.6px solid var(--oro);padding-bottom:1mm}
.alerta{border:1px solid #B8683F;background:#FBF1EA;border-radius:2mm;padding:3mm 4mm;margin:3mm 0;font-size:8.8pt;break-inside:avoid}
.alerta strong{color:#8A4A28}
.cierre{margin-top:4mm}
.rec,.reto{break-inside:avoid}
.mimo{break-before:avoid}
.rec{background:var(--verde);color:var(--crema);border-radius:2.5mm;padding:3.5mm 4.5mm;margin-bottom:3mm}
.rec .kicker{color:var(--oro)}
.rec p{font-family:'Cormorant Garamond',serif;font-size:13pt;line-height:1.3;margin:1mm 0 0;color:var(--crema)}
.reto{border:1px solid var(--oro);border-radius:2.5mm;padding:3.5mm 4.5mm;display:flex;gap:3.5mm;align-items:flex-start;margin-bottom:3mm;background:#fff}
.box{flex:0 0 5mm;height:5mm;border:1.3px solid var(--oro-osc);border-radius:1mm;margin-top:.8mm}
.reto p{margin:0}
.mimo{display:flex;gap:2.5mm;align-items:center;font-size:9pt;color:var(--mut)}
.mimo strong{color:var(--oro-osc)}
.indice .parte{break-after:avoid;font-family:'Cinzel',serif;font-size:7.8pt;letter-spacing:.2em;color:var(--oro-osc);margin:4mm 0 1.5mm}
.indice .cap{display:flex;gap:3mm;padding:1.4mm 0;border-bottom:.5px solid #E7DFCF;font-size:9.4pt}
.indice .cap{break-inside:avoid}
.indice .cap .pg{margin-left:auto;flex:0 0 auto;font-family:'Montserrat',sans-serif;font-size:8.6pt;color:var(--oro-osc)}
.indice .cap span{flex:0 0 7mm;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:12pt;color:var(--oro-osc);line-height:1.1}
.semana{margin-bottom:4mm;break-inside:avoid}
.semana h4{font-family:'Cinzel',serif;font-size:8.4pt;letter-spacing:.14em;color:#fff;background:var(--verde);padding:2mm 3mm;border-radius:1.5mm 1.5mm 0 0}
.dia{display:flex;gap:3mm;align-items:flex-start;padding:1.8mm 3mm;border:1px solid #E7DFCF;border-top:none;font-size:8.9pt;line-height:1.4}
.dia .n{flex:0 0 11mm;font-family:'Cinzel',serif;font-size:7.4pt;color:var(--oro-osc);padding-top:.5mm}
.dia .t{flex:1}
.dia .box{flex:0 0 4mm;height:4mm;margin-top:.3mm}
.carta{font-family:'Cormorant Garamond',serif;font-size:13.5pt;line-height:1.5}
.carta p{margin-bottom:3.2mm}
.firma{font-family:'Cinzel',serif;font-size:8pt;letter-spacing:.2em;color:var(--oro-osc);margin-top:4mm}
.aviso{font-size:7.8pt;color:var(--mut);border-top:.6px solid var(--oro);padding-top:3mm;margin-top:8mm}
.fin h2{font-family:'Cormorant Garamond',serif;font-size:24pt;font-weight:600;color:var(--crema)}
"""

def tapa():
    return f"""<section class="full tapa"><div class="marco"></div>
{EMBLEMA}
<h1 class="oro">Un día<br>a la vez</h1>
<div class="sub oro">{C.SUBTITULO}</div>
<div class="orn">{HOJA}</div>
<div class="lema caps">{C.LEMA}</div>
<div class="marca caps">{C.MARCA}</div></section>"""

PG = {}
_pg = os.path.join(OUT, "paginas.json")
if os.path.exists(_pg):
    PG = json.load(open(_pg, encoding="utf-8"))

def pg(k):
    return f'<b class="pg">{PG[k]}</b>' if k in PG else ""

def indice():
    out = ['<section class="sec indice"><div class="kicker">Contenido</div><h2 class="t">Índice</h2>',
           f'<div class="cap"><span>·</span>Esto no es otra dieta{pg("intro")}</div><div class="cap"><span>·</span>Cómo usar este libro{pg("usar")}</div>']
    n = 0
    for i, parte in enumerate(C.PARTES):
        out.append(f'<div class="parte">Parte {parte["num"]} · {parte["titulo"]}</div>')
        for c in C.CAPITULOS:
            if c["parte"] == i:
                n += 1
                out.append(f'<div class="cap"><span>{n}</span>{html.escape(c["titulo"])}{pg(str(n))}</div>')
    out.append('<div class="parte">Para terminar</div>')
    out.append(f'<div class="cap"><span>21</span>Tu plan de 21 días para arrancar{pg("plan")}</div>')
    out.append(f'<div class="cap"><span>✉</span>Carta para el día que quieras rendirte{pg("carta")}</div></section>')
    return "".join(out)

def intro():
    i, u = C.INTRO, C.COMO_USAR
    return (f'<section class="sec"><div class="kicker">Introducción</div><h2 class="t">{i["titulo"]}</h2>{ps(i["parrafos"])}'
            f'<div class="orn">{HOJA}</div><div class="kicker">Antes de empezar</div><h2 class="t">{u["titulo"]}</h2>'
            f'{ps(u["parrafos"])}{ul(u["lista"])}<p>{md(u["cierre"])}</p></section>')

def divisor(p):
    return (f'<section class="full divisor"><div class="marco"></div><div class="num caps">Parte {p["num"]}</div>'
            f'<h2>{p["titulo"]}</h2><div class="orn">{HOJA}</div><div class="lema">{p["lema"]}</div></section>')

def capitulo(n, c):
    parte = C.PARTES[c["parte"]]["num"]
    partes = [f'<section class="sec"><div class="num-cap">{n:02d}</div><div class="linea"></div><div class="kicker">Parte {parte} · Capítulo {n}</div><h2 class="t">{html.escape(c["titulo"])}</h2>',
              f'<div class="frase"><div class="kicker">Frase para hoy</div><div class="q">«{html.escape(c["frase"])}»</div></div>',
              ps_drop(c.get("parrafos")), ul(c.get("lista"))]
    for titulo, items in c.get("bloques", []):
        partes.append(f'<div class="bloque"><h4>{titulo}</h4>{ul(items)}</div>')
    partes.append(ps(c.get("parrafos2")))
    if c.get("alerta"):
        partes.append(f'<div class="alerta"><strong>Importante:</strong> {md(c["alerta"])}</div>')
    partes.append(f'''<div class="cierre">
<div class="rec"><div class="kicker">Recordatorio</div><p>{md(c["recordatorio"])}</p></div>
<div class="reto"><div class="box"></div><div><div class="kicker">Mini reto</div><p>{md(c["reto"])}</p></div></div>
<div class="mimo">{HOJA}<span><strong>Tu mimo:</strong> {md(c["mimo"])}</span></div></div></section>''')
    return "".join(partes)

def plan():
    P = C.PLAN_21
    out = [f'<section class="sec"><div class="kicker">Para terminar</div><h2 class="t">{P["titulo"]}</h2><p>{md(P["intro"])}</p>']
    d = 0
    for titulo, dias in P["semanas"]:
        out.append(f'<div class="semana"><h4>{titulo}</h4>')
        for t in dias:
            d += 1
            out.append(f'<div class="dia"><span class="n">Día {d}</span><span class="t">{md(t)}</span><span class="box"></span></div>')
        out.append('</div>')
    out.append('</section>')
    return "".join(out)

def carta():
    K = C.CARTA
    return (f'<section class="sec"><div class="kicker">Cierre</div><h2 class="t">{K["titulo"]}</h2>'
            f'<div class="carta">{ps(K["parrafos"])}</div><div class="firma">— {K["firma"]}</div>'
            f'<div class="aviso">{html.escape(C.AVISO)}</div></section>')

def contratapa():
    return (f'<section class="full fin"><div class="marco"></div>{EMBLEMA}<h2>No tienes que hacerlo perfecto.</h2>'
            f'<h2 class="oro" style="font-style:italic">Solo tienes que volver.</h2><div class="orn">{HOJA}</div>'
            f'<div class="caps" style="font-size:9pt;color:#C9A35B">{C.MARCA}</div></section>')

def build():
    body = [tapa(), indice(), intro()]
    n = 0
    for i, p in enumerate(C.PARTES):
        body.append(divisor(p))
        for c in C.CAPITULOS:
            if c["parte"] == i:
                n += 1
                body.append(capitulo(n, c))
    body += [plan(), carta(), contratapa()]
    doc = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{C.TITULO}</title><style>{CSS}</style></head><body>{"".join(body)}</body></html>'
    path = os.path.join(OUT, "principal.html")
    open(path, "w", encoding="utf-8").write(doc)
    print(path)

if __name__ == "__main__":
    build()
