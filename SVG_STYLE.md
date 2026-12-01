# SVG_STYLE.md — Illustration Specification

Normative specification for every figure in `assets/`. Derived from inspection of the Algebrica corpus (`github.com/antoniolupetti/algebrica`, 375 instructional SVGs) and adapted to physics.

## 1. Governing idea

One figure, one relationship. A figure exists to answer a single question the text raises — *what changes? what is bounded? what is compared? what is measured?* If the text is understandable without the figure, do not draw it.

Reduce everything that carries no physical meaning; never remove a distinction required for correctness: arrow direction, sign, which surface is Gaussian, which end is positive, where the axis lies.

## 2. Canvas and geometry

- Unitless `width`, `height`, and matching `viewBox`, e.g. `width="320" height="240" viewBox="0 0 320 240"`.
- Tight bounding box: no more than ~8 units of padding around the extreme geometry, except where a label needs room.
- Coordinates on a 1-unit grid; integer coordinates where possible.
- Transparent background. Never a background rectangle unless the figure is a plot region that must be filled.
- Typical sizes: inline object diagram 280×200 to 360×260; graph 320×240; multi-panel 480×260 or stacked.
- Stroke, text, and geometry scale together: draw at final size, do not rescale via transform.

## 3. Line grammar

| Element | Stroke | Width | Notes |
| --- | --- | --- | --- |
| Primary geometry (object outline, curve, wire, field line of interest) | `#30343B` | 2 | `stroke-linecap="round" stroke-linejoin="round"` |
| Secondary geometry (adjoining surface, de-emphasized curve) | `#A0A5AD` | 1.4 | |
| Axes, guides, projections, construction lines | `#A0A5AD` | 1 | `stroke-dasharray="4 4"` for projections only |
| Filled area / region of integration | `#537DA6` | 1 | `fill-opacity="0.10"`, same-color stroke |
| Field lines of a second sign or role | `#B96565` | 1.4 | |
| Containers: circuits, boundaries, Gaussian surfaces | `#30343B` | 1.4 | Gaussian surface dashed `6 4` |

- Dashed lines mean *imaginary or derived*: projections, extensions, reference geometry, Gaussian surfaces, path segments not physically present.
- Never mix dash patterns within one figure beyond the two above.
- Arrowheads: define once per file in `<defs>` as a `<marker>` (`markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"` with a filled triangle path), then reference by the same `marker-end` id across the file. Arrowhead length ≈ 8–10 units, never larger than the line's visual weight suggests.
- Vectors: stroke width 2, arrowhead at the tip only, label at the tail side, offset ~6 units perpendicular to the shaft.

## 4. Typography

- One root `<g>` carrying `font-family="Helvetica, Arial, sans-serif"`, `font-weight="normal"`, `fill="#30343B"`.
- Symbol and quantity labels: 13 units, centered with `text-anchor="middle"` or `"start"` as placement requires.
- Axis tick labels and small annotations: 11 units, `fill="#A0A5AD"`.
- Captions inside the figure: avoid. The prose carries explanation; a figure label names a quantity, not a process.
- Greek letters and math: use Unicode (`θ`, `ω`, `μ₀`, `ε₀`, `Δ`, `∫`) or `<tspan baseline-shift="sub"|"super" font-size="9">` for sub/superscripts. Keep text live — never convert labels to paths.
- Italic only for variable names where a serif-free italic distinguishes them (`<tspan font-style="italic">`); upright for units and labels such as `max`, `cm`, `N`.
- Labels: at least 4 units clear of any stroke; no label may cross a stroke or another label. Rotate only to follow a slanted axis, and only up to 90°.

## 5. Color

Monochromatic by default (`#30343B` + `#A0A5AD`). Introduce a muted color only to separate two things the learner must not confuse. Fixed semantic assignments, identical in both textbooks:

| Meaning | Color |
| --- | --- |
| Primary geometry, positive charge, current direction, applied force | `#30343B` |
| Auxiliary geometry, construction, negative charge, opposing force | `#A0A5AD` |
| Electric field, magnetic field into/out of page, flux | `#537DA6` |
| Heat, friction, dissipation, induced current opposing change | `#B96565` |
| Energy, potential, conservative quantity | `#648D79` |
| Emphasis on a measured interval or total | `#B29459` |
| Rotational quantity, angular momentum, torque | `#8276A8` |

Never encode meaning in color alone: pair every color distinction with a label, dash pattern, or arrowhead difference. Fills are translucent (`fill-opacity` 0.08–0.14) or hatched, never opaque.

## 6. Physics-specific grammar

- **Free-body diagram:** object as a small filled square or circle (`r=4`), forces as arrows from the body's center, no component arrows unless decomposition is the point; if it is, draw components dashed in `#A0A5AD` and the resultant solid.
- **Coordinate axes:** `x` right, `y` up, origin marked; label axes at the arrow tips, not mid-axis.
- **Graphs:** axis arrows, tick marks, labeled quantity and unit on each axis; curve as the only 2-width stroke; shaded area bounded by two vertical dashed guides.
- **Fields:** field lines never cross; spacing encodes magnitude; arrowheads midway along each line; symmetries (radial, uniform, dipolar) must be geometrically exact.
- **Circuits:** rectangular loops, 1.4 width, component symbols at least 20 units wide, current arrows outside the wire with a label, junctions as filled dots.
- **Gaussian/Amperian surfaces:** dashed closed curve, label `S` or the radius, no fill.
- **Rotational systems:** axis of rotation as a dash-dot line, `ω` arrow curling or straight with the axis defined, radius drawn from axis to the point of application.

## 7. Required source structure

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="320" height="240" viewBox="0 0 320 240" role="img" aria-labelledby="t d">
  <title id="t">Short physical description of the figure</title>
  <desc id="d">What the figure shows and the relationship it encodes.</desc>
  <defs>
    <marker id="arrow" ...>...</marker>
  </defs>
  <g font-family="Helvetica, Arial, sans-serif" font-size="13" fill="#30343B" stroke-linecap="round" stroke-linejoin="round">
    ...
  </g>
</svg>
```

Group logically (`<g id="axes">`, `<g id="field-lines">`, `<g id="labels">`). No `<script>`, no `<image>`, no external `href`, no CSS `@import`, no embedded fonts, no filters, gradients, shadows, or textures. Native primitives (`line`, `rect`, `circle`, `path`) over exotic constructs; `<path>` curves computed from the actual function, not eyeballed.

## 8. Verification checklist

- [ ] Rendered at 1× and at 2× and visually inspected.
- [ ] Arrow directions and signs physically correct; no arrow points into a region it should leave.
- [ ] Geometry exact: circles circular, tangents tangent, field lines perpendicular to conductors.
- [ ] No clipping, no label overlap, no stroke overlapping text.
- [ ] `viewBox` tight and matching `width`/`height`.
- [ ] Colors only from the palette; semantic assignment matches the table.
- [ ] Markers resolve; text is live; `<title>` and `<desc>` present.
- [ ] Consistent with the other figures in the same unit and the other textbook.
