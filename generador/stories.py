"""Historias de Instagram 9:16 (1080x1920) con la estética DPRO.
Instagram no permite stickers (encuestas, preguntas) por API: la interacción se pide por mensaje directo.
Uso:
  python3 generador/stories.py post <portada.jpg> "<KICKER>" "<título>" <salida.jpg>
  python3 generador/stories.py ab <render_a.jpg> "<nombre A>" <render_b.jpg> "<nombre B>" "<pregunta>" <salida.jpg>
  python3 generador/stories.py quiz "<KICKER>" "<afirmación>" <salida.jpg>
  python3 generador/stories.py respuesta "<V|F>" "<afirmación>" "<explicación>" <salida.jpg>
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image  # noqa: E402
from slides3 import BG, INK, MUTED, RULE, ORANGE, T, wrap, logo  # noqa: E402
from slides4 import b64_cover  # noqa: E402

W, H = 1080, 1920


def doc(body, bg=BG):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'


def lines(x, y, text, size, maxw, fill=INK, weight=300, lh=1.18, anchor="start"):
    o = []
    for ln in wrap(text, size, maxw):
        o.append(T(x, y, ln, size, weight, fill, anchor))
        y += size * lh
    return "".join(o), y


def foot(text="Respondé por mensaje"):
    return (f'<line x1="72" y1="1740" x2="{W-72}" y2="1740" stroke="{RULE}" stroke-width="2"/>'
            + T(72, 1800, text, 34, 500, INK) + T(W - 72, 1800, "@dpro_proyectos_obras", 26, 500, MUTED, "end"))


def story_post(cover, kicker, titulo):
    img = b64_cover(cover, 840, 1050, focus=0.5)
    s, y = lines(120, 1440, titulo, 64, 840)
    return doc(logo(72, 90, 80) + T(W - 72, 140, "NUEVO POST", 26, 600, ORANGE, "end", ls=6)
               + f'<rect x="114" y="234" width="852" height="1062" rx="28" fill="#FFFFFF" stroke="{RULE}" stroke-width="2"/>'
               + f'<clipPath id="c"><rect x="120" y="240" width="840" height="1050" rx="24"/></clipPath>'
               + f'<image x="120" y="240" width="840" height="1050" clip-path="url(#c)" href="data:image/jpeg;base64,{img}"/>'
               + T(120, 1370, kicker, 24, 600, ORANGE, ls=5) + s
               + foot("Mirá el post completo en el perfil"))


def story_ab(ra, na, rb, nb, pregunta):
    a, b = b64_cover(ra, 456, 700, 0.6), b64_cover(rb, 456, 700, 0.6)
    s, _ = lines(72, 330, pregunta, 72, 936)
    o = [logo(72, 90, 80), T(W - 72, 140, "TU OPINIÓN", 26, 600, ORANGE, "end", ls=6), s]
    for i, (img, n, L) in enumerate([(a, na, "A"), (b, nb, "B")]):
        x = 72 + i * 480
        o.append(f'<clipPath id="k{i}"><rect x="{x}" y="640" width="456" height="700" rx="22"/></clipPath>')
        o.append(f'<image x="{x}" y="640" width="456" height="700" clip-path="url(#k{i})" href="data:image/jpeg;base64,{img}"/>')
        o.append(f'<circle cx="{x+64}" cy="704" r="40" fill="{ORANGE}"/>' + T(x + 64, 720, L, 44, 600, "#FFFFFF", "middle"))
        o.append(T(x, 1400, n, 34, 500, INK))
    o.append(T(72, 1560, "Escribinos A o B por mensaje", 44, 500, ORANGE))
    o.append(T(72, 1620, "Las más votadas inspiran los próximos diseños", 30, 400, MUTED))
    o.append(foot())
    return doc("".join(o))


def story_quiz(kicker, afirmacion):
    s, y = lines(72, 620, afirmacion, 84, 936)
    o = [logo(72, 90, 80), T(W - 72, 140, kicker, 26, 600, ORANGE, "end", ls=6),
         T(72, 480, "¿VERDADERO O FALSO?", 30, 600, MUTED, ls=6), s]
    for i, (L, t) in enumerate([("V", "Verdadero"), ("F", "Falso")]):
        yy = y + 120 + i * 170
        o.append(f'<rect x="72" y="{yy}" width="936" height="130" rx="65" fill="none" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<circle cx="137" cy="{yy+65}" r="44" fill="{ORANGE}"/>' + T(137, yy + 81, L, 44, 600, "#FFFFFF", "middle"))
        o.append(T(210, yy + 80, t, 44, 400, INK))
    o.append(T(72, 1640, "Respondé V o F · Hoy a la noche, la respuesta", 32, 400, MUTED))
    o.append(foot())
    return doc("".join(o))


def story_respuesta(vf, afirmacion, explicacion):
    ok = "VERDADERO" if vf.upper().startswith("V") else "FALSO"
    s1, y = lines(72, 560, afirmacion, 54, 936, MUTED)
    s2, _ = lines(72, y + 260, explicacion, 46, 936, INK, 400, 1.3)
    return doc(logo(72, 90, 80) + T(W - 72, 140, "LA RESPUESTA", 26, 600, ORANGE, "end", ls=6) + s1
               + T(66, y + 150, ok, 120, 300, ORANGE) + s2
               + foot("Escribí PLANO por WhatsApp"))


def story_photo(img, kicker, titulo, texto, pie="Imagen ilustrativa · Proyecto DPRO", cta="Escribí PLANO por WhatsApp"):
    """Historia con foto de Gemini a sangre completa y texto mínimo sobre degradés."""
    from slides4 import LOGO_W
    b = b64_cover(img, W, H, focus=0.5)
    s1, y = lines(72, 1470, titulo, 76, 936, "#FFFFFF", 300, 1.12)
    s2, _ = lines(72, y + 10, texto, 34, 900, "#E8E4DE", 400, 1.35)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<image x="0" y="0" width="{W}" height="{H}" href="data:image/jpeg;base64,{b}"/>'
            '<defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.55"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
            '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1114" stop-opacity="0"/>'
            '<stop offset="0.45" stop-color="#0E1114" stop-opacity="0.78"/><stop offset="1" stop-color="#0E1114" stop-opacity="0.95"/></linearGradient></defs>'
            f'<rect width="{W}" height="300" fill="url(#t)"/><rect y="1180" width="{W}" height="740" fill="url(#b)"/>'
            f'<image x="72" y="80" width="84" height="{84*357/456:.0f}" href="data:image/png;base64,{LOGO_W}"/>'
            + T(W - 72, 130, kicker, 26, 600, "#FFFFFF", "end", ls=6)
            + s1 + s2
            + f'<line x1="72" y1="1770" x2="{W-72}" y2="1770" stroke="#FFFFFF" stroke-opacity="0.3" stroke-width="2"/>'
            + T(72, 1830, cta, 32, 600, ORANGE) + T(W - 72, 1830, pie, 22, 400, "#AEB8C2", "end")
            + '</svg>')


def save(svg, out):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    tmp = out + ".svg"
    open(tmp, "w").write(svg)
    subprocess.run(["rsvg-convert", tmp, "-o", out + ".png"], check=True)
    Image.open(out + ".png").convert("RGB").save(out, "JPEG", quality=92, optimize=True)
    os.remove(tmp); os.remove(out + ".png")
    print(out)


if __name__ == "__main__":
    k, a = sys.argv[1], sys.argv[2:]
    if k == "post":
        save(story_post(a[0], a[1], a[2]), a[3])
    elif k == "ab":
        save(story_ab(*a[:5]), a[5])
    elif k == "quiz":
        save(story_quiz(a[0], a[1]), a[2])
    elif k == "respuesta":
        save(story_respuesta(a[0], a[1], a[2]), a[3])
