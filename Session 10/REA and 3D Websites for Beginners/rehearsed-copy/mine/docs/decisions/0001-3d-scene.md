# 0001: 3D scene, ideas learned from folio-2019

Date: 20 December 2026

- **Source:** Bruno Simon's 2019 portfolio, github.com/brunosimon/folio-2019, studied read-only with REA.
- **Licence:** MIT. We copied none of its code, so no licence text is carried into our files. We still credit the source here.
- **What we learned (ideas only, see blueprint.md):** a hidden physics world copied into a drawing world, keys as on/off switches, a camera that follows by a fraction each frame, fake light with a matcap, and flat fake shadows.
- **What is ours:** scene.html, its subject, its layout, its colours, its text and all its code, written from blueprint.md alone.
- **Comparison (20 December 2026):** 165 non-blank lines in scene.html were compared with every .js, .glsl and .html file under folio-2019/src after trimming whitespace.
  - 15 lines matched exactly: 9 HTML skeleton tags (DOCTYPE, html, head, body, closing script) and 6 lone `}`.
  - 0 matching lines were longer than 20 characters.
  - Shared names are standard three.js or browser words (PerspectiveCamera, ShaderMaterial, addEventListener, ArrowUp). No copied easing value (0.15), shader text or comment was found.
- **Limit of this check:** it finds copied lines, not copied ideas or lightly reworded code. It supports, but does not prove, that the work is original.
