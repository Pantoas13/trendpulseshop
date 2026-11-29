"""Pines de Pinterest con la marca TrendPulseShop (1000x1500), hechos con HTML y Playwright.

    python3 scripts/pines_marca.py            # genera todos en promo/ig/
    python3 scripts/pines_marca.py gta6       # solo uno

Diseño: titular en azul de marca, mosaico de 4 fotos y botón. Las fotos son de img/tipos/ y SOLO con
licencia CC0 (no exigen cita), y el pin dice "Imágenes ilustrativas". Sin logotipos ni capturas de terceros.
"""
import html
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "promo" / "ig"
FOTOS = RAIZ / "img" / "tipos"
# fotos con licencia CC0 según creditos-imagenes.html
CC0 = {"mando-1", "mando-2", "mando-3", "auriculares-1", "auriculares-2", "auriculares-3", "monitor-1", "monitor-2",
       "portatil-1", "portatil-2", "oficina-1", "oficina-2", "pc-1"}

PINES = {
    "gta6": {
        "eyebrow": "GUÍA PARA JUGADORES · PS5 Y XBOX",
        "titulo": "GTA 6: qué<br>necesitas",
        "fotos": [("mando-3", "Mando"), ("auriculares-1", "Cascos"), ("pc-1", "Setup"), ("mando-2", "Accesorios")],
        "sub": "10 ideas de lo más vendido en Amazon.es",
        "boton": "Ver la guía →",
    },
    "gamers_tps_1": {
        "eyebrow": "GUÍA DE REGALOS · NAVIDAD",
        "titulo": "Regalos<br>para gamers",
        "fotos": [("mando-2", "Mandos"), ("auriculares-1", "Auriculares"), ("pc-1", "Teclado y ratón"), ("monitor-1", "Monitor")],
        "sub": "13 ideas según su consola o su PC",
        "boton": "Ver la guía →",
    },
    "gamers_tps_2": {
        "eyebrow": "ANTES DE REGALAR",
        "titulo": "¿Regalo para<br>un gamer?",
        "fotos": [("mando-3", "Xbox"), ("mando-1", "PlayStation"), ("auriculares-2", "Cascos"), ("monitor-2", "PC")],
        "sub": "Mira dónde juega y elige entre 13 ideas",
        "boton": "13 ideas →",
    },
    "teletrabajo_tps_1": {
        "eyebrow": "GUÍA DE REGALOS · NAVIDAD",
        "titulo": "Regalos para<br>teletrabajar",
        "fotos": [("monitor-1", "Monitor"), ("portatil-2", "Soporte"), ("auriculares-2", "Cascos"), ("oficina-1", "Agenda")],
        "sub": "12 ideas para un despacho en casa mejor",
        "boton": "Ver la guía →",
    },
    "teletrabajo_tps_2": {
        "eyebrow": "IDEAS PARA EL DESPACHO",
        "titulo": "¿Trabaja<br>desde casa?",
        "fotos": [("pc-1", "Teclado y ratón"), ("portatil-1", "Portátil"), ("monitor-2", "Pantalla"), ("oficina-2", "Organizar")],
        "sub": "Regálale un despacho mejor: 12 ideas",
        "boton": "12 ideas →",
    },
}

PLANTILLA = """<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{{font-family:B;font-weight:800;src:url({f}/bricolage-grotesque-latin-800-normal.woff2)}}
@font-face{{font-family:I;font-weight:500;src:url({f}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:I;font-weight:700;src:url({f}/inter-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{width:1000px;height:1500px;background:#0A3DFF;font-family:I,sans-serif;overflow:hidden;position:relative}}
.top{{padding:64px 64px 0;color:#fff}}
.logo{{display:flex;align-items:center;gap:16px;font:800 36px B}}.logo i{{width:56px;height:56px;border-radius:13px;background:#fff;display:grid;place-items:center}}
.eb{{margin-top:44px;font:700 25px I;letter-spacing:5px;opacity:.85}}
h1{{margin-top:18px;font:800 118px/1.0 B;letter-spacing:-3px}}
.grid{{position:absolute;left:40px;right:40px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.t{{position:relative;height:345px;border-radius:26px;overflow:hidden;background:#15171C}}
.t img{{width:100%;height:100%;object-fit:cover;display:block}}
.t span{{position:absolute;left:18px;bottom:18px;background:#fff;color:#15171C;font:700 30px I;padding:10px 20px;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.25)}}
.pie{{position:absolute;left:0;right:0;bottom:0;height:200px;background:#F6F3EE;padding:34px 40px;display:flex;justify-content:space-between;align-items:center;gap:24px}}
.pie .s{{font:800 38px/1.15 B;color:#15171C;max-width:520px}}.pie small{{display:block;margin-top:10px;font:500 21px I;color:#5B6170}}
.btn{{background:#E8501E;color:#fff;font:700 34px I;padding:26px 34px;border-radius:18px;white-space:nowrap}}
</style></head><body>
<div class="top"><div class="logo"><i><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0A3DFF" stroke-width="3.2" stroke-linecap="round"><path d="M7 17L17 7M9 7h8v8"/></svg></i>TrendPulseShop</div>
<p class="eb">{eyebrow}</p><h1>{titulo}</h1></div>
<div class="grid">{tiles}</div>
<div class="pie"><div><p class="s">{sub}</p><small>Imágenes ilustrativas · Precio de hoy en Amazon · #publicidad</small></div><span class="btn">{boton}</span></div>
</body></html>"""


def html_pin(datos):
    for foto, _ in datos["fotos"]:
        if foto not in CC0:
            raise ValueError(f"{foto}: solo se usan fotos CC0 en los pines")
    tiles = "".join(f'<div class="t"><img src="{(FOTOS / (foto + ".webp")).as_uri()}" alt=""><span>{html.escape(et)}</span></div>'
                    for foto, et in datos["fotos"])
    return PLANTILLA.format(f=(RAIZ / "marca" / "fuentes").as_uri(), eyebrow=html.escape(datos["eyebrow"]),
                            titulo=datos["titulo"], tiles=tiles, sub=html.escape(datos["sub"]),
                            boton=html.escape(datos["boton"]))


def generar(nombres):
    from playwright.sync_api import sync_playwright
    SALIDA.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page(viewport={"width": 1000, "height": 1500})
        for n in nombres:
            tmp = SALIDA / f".pin_{n}.html"
            tmp.write_text(html_pin(PINES[n]), encoding="utf-8")
            pag.goto(tmp.as_uri())
            pag.wait_for_timeout(400)
            pag.screenshot(path=str(SALIDA / f"pin_{n}.png"))
            tmp.unlink()
            print("creado", SALIDA / f"pin_{n}.png")
        nav.close()


if __name__ == "__main__":
    generar(sys.argv[1:] or list(PINES))
