#!/usr/bin/env python3
"""Construye index.html y compositions/*.html a partir de src/.

- /*SHARED*/  -> src/shared.css (identidad Gobernación: manual de identidad)
- /*HELPERS*/ -> src/helpers.js (palabras con desenfoque, entrada flotante, zoom sobre capturas)
- <i data-icon="x" ...></i> -> SVG Lucide (ISC) en línea
- <!--SFX--> -> efectos desde tools/sfx.json

Uso: python3 tools/build.py
"""
import json, re, glob, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(ROOT, "tools/icons")
SHARED = open(os.path.join(ROOT, "src/shared.css"), encoding="utf-8").read()
HELPERS = open(os.path.join(ROOT, "src/helpers.js"), encoding="utf-8").read()
TOTAL = float(re.search(r'data-composition-id="main"[^>]*data-duration="([\d.]+)"',
                        open(os.path.join(ROOT, "src/index.html"), encoding="utf-8").read()).group(1))


def icon(name, attrs):
    raw = open(os.path.join(ICONS, f"{name}.svg"), encoding="utf-8").read()
    inner = re.sub(r"\s+", " ", re.search(r"<svg[^>]*>(.*)</svg>", raw, re.S).group(1)).strip()
    return (f'<svg {attrs} data-icon="{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


def sfx_tags():
    items = json.load(open(os.path.join(ROOT, "tools/sfx.json"), encoding="utf-8"))
    out, lanes = [], []
    for i, it in enumerate(items, 1):
        name, t, vol, note = it[0], it[1], it[2], it[3]
        src = f"assets/audio/{name}.mp3"
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                             os.path.join(ROOT, src)]).decode().strip())
        dur = round(min(dur, 3.0, TOTAL - t), 3)
        lane = next((k for k, e in enumerate(lanes) if e <= t), None)
        if lane is None:
            lanes.append(0); lane = len(lanes) - 1
        lanes[lane] = t + dur
        out.append(f'      <audio id="sfx-{i:02d}" class="clip" src="{src}" data-start="{t}" data-duration="{dur}" '
                   f'data-track-index="{12 + lane}" data-volume="{vol}" data-audio-group="sfx"></audio><!-- {note} -->')
    return "\n".join(out)


def expand(s):
    s = s.replace("/*SHARED*/", SHARED).replace("/*HELPERS*/", HELPERS)
    if "<!--SFX-->" in s:
        s = s.replace("<!--SFX-->", sfx_tags())
    return re.sub(r'<i data-icon="([\w-]+)"([^>]*)></i>', lambda m: icon(m.group(1), m.group(2).strip()), s)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(ROOT, "src/*.html"))):
        name = os.path.basename(f)
        out = os.path.join(ROOT, "index.html" if name == "index.html" else f"compositions/{name}")
        open(out, "w", encoding="utf-8").write(expand(open(f, encoding="utf-8").read()))
        print("built", os.path.relpath(out, ROOT))
