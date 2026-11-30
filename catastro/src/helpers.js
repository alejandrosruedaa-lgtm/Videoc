      // ---- ayudas compartidas (tools/build.py las inserta en cada escena) ----
      const Q = (s) => document.querySelectorAll(s);
      // Palabras que entran con desenfoque de movimiento, sincronizadas con la voz
      function words(tl, sel, times, o) {
        o = o || {};
        Q(sel + " .w").forEach((w, i) => {
          const t = times[Math.min(i, times.length - 1)];
          tl.fromTo(w, { y: o.y == null ? 46 : o.y, opacity: 0, filter: "blur(12px)" },
            { y: 0, opacity: 1, filter: "blur(0px)", duration: o.d || 0.4, ease: "power3.out" }, Math.max(0, t - 0.08));
        });
      }
      // Pantalla que entra flotando: desde abajo, leve rotación, sombra
      function floatIn(tl, sel, t, o) {
        o = o || {};
        tl.fromTo(sel, { y: o.y == null ? 300 : o.y, x: o.x || 0, rotation: o.r == null ? 4 : o.r, rotationX: 14, opacity: 0, scale: o.s || 0.9 },
          { y: 0, x: 0, rotation: o.r2 || 0, rotationX: 0, opacity: 1, scale: 1, duration: o.d || 0.95, ease: "back.out(1.15)" }, t);
      }
      // Ajusta marcos de navegador: tamaño de la vista y posición de resaltados (coordenadas de la captura original)
      function setupFrames() {
        Q("#root .bw-view").forEach((v) => {
          const W = +v.dataset.w, Hh = +v.dataset.h, cv = v.querySelector(".bw-cv"), k = W / +cv.dataset.nw;
          v.style.width = W + "px"; v.style.height = Hh + "px"; v.parentElement.style.width = W + "px";
          cv.dataset.k = k; cv.querySelector("img").style.width = W + "px";
          cv.querySelectorAll("[data-r]").forEach((e) => {
            const [x, y, w, h] = e.dataset.r.split(",").map(Number);
            e.style.left = x * k + "px"; e.style.top = y * k + "px"; e.style.width = w * k + "px"; e.style.height = h * k + "px";
          });
        });
      }
      // Encuadre de cámara sobre una zona [x, y, ancho, alto] de la captura original
      function view(cvSel, r) {
        const cv = document.querySelector(cvSel), v = cv.parentElement;
        const W = +v.dataset.w, Hh = +v.dataset.h, k = +cv.dataset.k, nw = +cv.dataset.nw, nh = +cv.dataset.nh;
        const s = Math.max(1, Math.min(W / (r[2] * k), Hh / (r[3] * k)));
        let x = W / 2 - (r[0] + r[2] / 2) * k * s, y = Hh / 2 - (r[1] + r[3] / 2) * k * s;
        x = Math.min(0, Math.max(W - nw * k * s, x)); y = Math.min(0, Math.max(Hh - nh * k * s, y));
        return { scale: s, x: x, y: y };
      }
      // Resaltado menta que aparece y respira
      function glowIn(tl, sel, t) {
        tl.fromTo(sel, { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
      }
      // ---- fin de ayudas ----
