# Contractual | Gerencia de Catastro — video institucional

Proyecto HyperFrames (1920×1080, 30 fps, 83,6 s) que presenta el sitio «Contractual | Gerencia Catastro»
(Departamento Administrativo de Planeación, Gobernación de Antioquia). Identidad del Manual de la Gobernación
(misma familia visual que el video del Observatorio).

- `src/` — fuentes editables: `index.html`, 13 escenas (`s01`…`s13`), `shared.css`, `helpers.js`.
  `python3 tools/build.py` genera `index.html` y `compositions/`. **Edita en `src/` y vuelve a construir.**
- `assets/capturas/` — capturas recortadas (sin barras de Outlook/OneDrive ni íconos de Word), con datos de ejemplo.
- `assets/voz.mp3` — DIALOGO CONTRACTUAL.mp3; `assets/voz_words.json` — tiempos por palabra (transcripción ElevenLabs).
- `tools/` — `build.py`, `captions.py` (subtítulos + `../salida/catastro/subtitulos.srt`), `sfx.json`, `master.py`.

Render:
```bash
python3 tools/captions.py && python3 tools/build.py
npx hyperframes render --quality delivery --crf 14 -o final_raw.mp4
python3 tools/master.py final_raw.mp4 ../salida/catastro/contractual_gerencia_catastro.mp4
```
