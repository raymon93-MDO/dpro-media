"""Reel envolvente 9:16 (1080x1920), 10-12 s, a partir de clips de Gemini (Veo).
Guion: tomas cortas con frase grande desde 0 s, leyenda "Render ilustrativo" fija y cierre con pregunta + "Escribí PLANO".

Uso: python3 generador/reel_envolvente.py guion.json salida.mp4
guion.json = {
  "tomas": [{"clip": "a.mp4", "desde": 0.0, "dur": 4.0, "texto": "¿Te imaginás vivir acá?", "chico": ""}, ...],
  "cierre": {"pregunta": "¿Dormitorio arriba o abajo?", "accion": "Comentá 1 o 2"},
  "leyenda": "Render ilustrativo · Proyecto DPRO"
}
La última toma lleva el cierre encima durante sus últimos 2,2 s.
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slides3 import ORANGE, T, wrap  # noqa: E402
from slides4 import LOGO_W  # noqa: E402

W, H, X, CIERRE = 1080, 1920, 0.3, 2.2


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'


def png(s, path):
    open(path + ".svg", "w").write(s)
    subprocess.run(["rsvg-convert", path + ".svg", "-o", path], check=True)


SHADOW = ('<defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.78"/>'
          '<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
          '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
          '<stop offset="1" stop-color="#000" stop-opacity="0.7"/></linearGradient>'
          '<filter id="s"><feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#000" flood-opacity="0.55"/></filter></defs>')


def frase(texto, chico=""):
    o = [SHADOW, f'<rect width="{W}" height="900" fill="url(#t)"/>', '<g filter="url(#s)">']
    y = 300
    for ln in wrap(texto, 92, 940):
        o.append(T(70, y, ln, 92, 600, "#FFFFFF"))
        y += 104
    if chico:
        o.append(f'<rect x="72" y="{y-18}" width="64" height="6" fill="{ORANGE}"/>')
        o.append(T(72, y + 44, chico, 44, 600, "#FFFFFF"))
    o.append("</g>")
    return svg("".join(o))


def base(leyenda):
    return svg(SHADOW + f'<rect y="1600" width="{W}" height="320" fill="url(#b)"/>'
               + f'<image x="70" y="80" width="90" height="{90*357/456:.0f}" href="data:image/png;base64,{LOGO_W}"/>'
               + T(72, 1860, leyenda, 28, 500, "#FFFFFF"))


def cierre(pregunta, accion):
    o = [f'<rect width="{W}" height="{H}" fill="#0E1114" fill-opacity="0.72"/>']
    y = 760
    for ln in wrap(pregunta, 88, 940):
        o.append(T(W / 2, y, ln, 88, 600, "#FFFFFF", "middle"))
        y += 100
    o.append(T(W / 2, y + 30, accion, 56, 500, ORANGE, "middle"))
    o.append(f'<line x1="240" y1="{y+120}" x2="{W-240}" y2="{y+120}" stroke="#FFFFFF" stroke-opacity="0.4" stroke-width="2"/>')
    o.append(T(W / 2, y + 220, "Escribí PLANO", 84, 600, "#FFFFFF", "middle"))
    o.append(T(W / 2, y + 290, "por WhatsApp", 40, 400, "#E8E4DE", "middle"))
    return svg("".join(o))


def main(guion_path, out):
    g = json.load(open(guion_path))
    tomas = g["tomas"]
    d = tempfile.mkdtemp()
    # fotos fijas (etapas de obra, ambientes) → clip con zoom lento y audio en silencio
    for i, t in enumerate(tomas):
        if t.get("img"):
            n_fr = int(round((t["dur"] + 0.2) * 30))
            z = t.get("zoom", 0.0006)
            tmp = f"{d}/img{i}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", t["img"],
                            "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                            "-filter_complex", f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
                            f"zoompan=z='1+{z}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n_fr}:s={W}x{H}:fps=30[v]",
                            "-map", "[v]", "-map", "1:a", "-t", f"{t['dur'] + 0.2}", "-c:v", "libx264", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", tmp], check=True)
            t["clip"], t["desde"] = tmp, 0.0
    ins, fc = [], []
    for i, t in enumerate(tomas):
        ins += ["-ss", str(t["desde"]), "-t", str(t["dur"]), "-i", t["clip"]]
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,format=yuv420p,setsar=1[v{i}]")
        fc.append(f"[{i}:a]asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[a{i}]")
    # fundidos entre tomas
    off, cur, acur, starts = 0.0, "v0", "a0", [0.0]
    for i in range(1, len(tomas)):
        off += tomas[i - 1]["dur"] - X
        starts.append(off)
        fc.append(f"[{cur}][v{i}]xfade=transition=fade:duration={X}:offset={off:.3f}[x{i}]")
        fc.append(f"[{acur}][a{i}]acrossfade=d={X}[ax{i}]")
        cur, acur = f"x{i}", f"ax{i}"
    total = off + tomas[-1]["dur"]
    n = len(tomas)
    # capas de texto
    png(base(g.get("leyenda", "Render ilustrativo · Proyecto DPRO")), f"{d}/base.png")
    png(cierre(g["cierre"]["pregunta"], g["cierre"]["accion"]), f"{d}/cierre.png")
    layers = [f"{d}/base.png", f"{d}/cierre.png"]
    for i, t in enumerate(tomas):
        png(frase(t["texto"], t.get("chico", "")), f"{d}/f{i}.png")
        layers.append(f"{d}/f{i}.png")
    for p in layers:
        ins += ["-loop", "1", "-framerate", "30", "-t", f"{total}", "-i", p]
    L0 = n
    fc.append(f"[{cur}][{L0}:v]overlay=0:0[o0]")
    t_c = total - CIERRE
    fc.append(f"[{L0+1}:v]format=rgba,fade=t=in:st={t_c}:d=0.35:alpha=1[cl]")
    last = "o0"
    for i in range(n):
        s = starts[i] + (X if i else 0)
        e = t_c if i == n - 1 else starts[i + 1]
        fc.append(f"[{L0+2+i}:v]format=rgba,fade=t=in:st={s:.2f}:d=0.15:alpha=1,fade=t=out:st={e-0.2:.2f}:d=0.2:alpha=1[f{i}]")
        fc.append(f"[{last}][f{i}]overlay=0:0[o{i+1}]")
        last = f"o{i+1}"
    fc.append(f"[{last}][cl]overlay=0:0,format=yuv420p[vo]")
    fc.append(f"[{acur}]volume=1.8,afade=t=out:st={total-1.2:.2f}:d=1.2[ao]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
           "-t", f"{total}", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(out, f"{total:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
