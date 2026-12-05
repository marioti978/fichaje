"""© 2026 Mario. Todos los derechos reservados.
Capturas de la web de presentación, sacadas de la página real de fichar (../fichaje-google/Pagina.html)
con datos INVENTADOS (ninguna empresa ni persona real). Uso: python3 generar_capturas.py"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
PAGINA = AQUI.parent / 'fichaje-google' / 'Pagina.html'
EMPRESA = 'Empresa de Ejemplo S.L.'
DIAS = [{'fecha': '02/12', 'tramos': '08:01–14:00', 'sinSalida': False},
        {'fecha': '03/12', 'tramos': '07:55–13:58  ·  15:00–17:02', 'sinSalida': False}]
BASE = {'ok': True, 'nombre': 'Laura Martín', 'empresa': EMPRESA, 'mes': '2026-12', 'mesActual': '2026-12',
        'mesAnterior': '2026-11', 'aviso': ''}
FUERA = dict(BASE, dentro=False, desde='', dias=[{'fecha': '01/12', 'tramos': '07:58–14:03', 'sinSalida': False}] + DIAS, total='20:09')
DENTRO = dict(BASE, dentro=True, desde='04/12 08:02', dias=DIAS + [{'fecha': '04/12', 'tramos': '08:02–ahora', 'sinSalida': False}], total='14:04')


def movil(nav, datos, mensaje, salida, oscuro=False):
    html = PAGINA.read_text(encoding='utf-8').replace('<?= clave ?>', 'demo').replace('<?!= datos ?>', json.dumps(datos))
    p = nav.new_page(viewport={'width': 390, 'height': 760}, device_scale_factor=2, color_scheme='dark' if oscuro else 'light')
    p.set_content(html)
    p.evaluate('([d, m]) => { pintar(d); if (m) mensaje(m); }', [datos, mensaje])
    p.screenshot(path=str(salida))
    p.close()


def icono(lado, salida):
    esc = 4; L = lado * esc
    img = Image.new('RGBA', (L, L), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, L - 1, L - 1], radius=int(L * .22), fill=(22, 50, 79))
    c, r = L / 2, L * .3
    d.ellipse([c - r, c - r, c + r, c + r], outline=(255, 255, 255), width=int(L * .07))
    w = int(L * .07)
    d.line([(c, c), (c, c - r * .62)], fill=(255, 255, 255), width=w)
    d.line([(c, c), (c + r * .5, c)], fill=(46, 168, 102), width=w)
    img.resize((lado, lado), Image.LANCZOS).save(salida)


with sync_playwright() as pw:
    nav = pw.chromium.launch()
    movil(nav, FUERA, '', AQUI / 'img' / 'movil-fuera.png')
    movil(nav, DENTRO, '✅ Entrada registrada: 04/12/2026 08:02', AQUI / 'img' / 'movil-dentro.png')
    movil(nav, DENTRO, '', AQUI / 'img' / 'movil-oscuro.png', oscuro=True)
    nav.close()
icono(64, AQUI / 'favicon.png')
icono(180, AQUI / 'img' / 'icono.png')
print('✓ capturas')
