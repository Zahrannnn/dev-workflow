# Accessibility checklist (WCAG 2.2 AA unless the NFRD says otherwise)

- [ ] Automated scan (axe via Playwright) — zero serious/critical violations
- [ ] Keyboard only: every action reachable, logical tab order, visible focus, no traps, Esc closes dialogs
- [ ] Semantic HTML: landmarks, one h1, heading order, buttons are buttons, links are links
- [ ] Every input has a programmatic label; errors associated (aria-describedby) and announced
- [ ] Required fields indicated in text, not colour only
- [ ] Contrast: text ≥ 4.5:1, large text ≥ 3:1, UI components & focus ≥ 3:1 — in every state & theme
- [ ] Images: meaningful alt text; decorative images empty alt
- [ ] Touch targets ≥ 24×24 CSS px (prefer 44×44)
- [ ] Zoom 200% / reflow at 320px without loss of content
- [ ] `prefers-reduced-motion` honoured without losing state feedback; nothing flashes > 3/s
- [ ] Dynamic updates announced (live regions) where needed; page title changes on navigation
- [ ] `lang` set; `dir="rtl"` and logical CSS properties for RTL locales
