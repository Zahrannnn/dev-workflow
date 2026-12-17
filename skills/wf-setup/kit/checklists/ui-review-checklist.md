# UI/UX review checklist (ui-judge, R4)

Check the **rendered** result at 390 / 768 / 1440 px.

## Fidelity
- [ ] Uses design tokens (colour, type, spacing, radius, elevation) — no hard-coded one-offs
- [ ] Uses shared components where the system owns the pattern
- [ ] Matches the surface mode in design-direction (Operate/Read = restraint; Persuade/Experience = POV)
- [ ] Avoids the listed anti-patterns

## Hierarchy & layout
- [ ] Primary task/action is obvious; not everything has equal weight
- [ ] Related items grouped tightly, distinct groups separated; more space above headings than below
- [ ] Aligned to the grid; no overflow or horizontal scroll on mobile; long text wraps sensibly
- [ ] Consistent with neighbouring screens (terminology, save behaviour, navigation)

## States & interaction
- [ ] Empty, loading, error, success, disabled, permission-denied states exist and read well
- [ ] Every control has hover, focus, active, disabled (and loading where async)
- [ ] Feedback after every action; destructive actions confirm or allow undo
- [ ] Long / missing / localized content handled

## Copy
- [ ] Product's own terms (glossary); controls name their action
- [ ] Errors name the problem and the recovery; consistent capitalization and punctuation

## Browser surfaces
- [ ] Focus rings, selection, scrollbars, tabular numerals themed or intentionally default
- [ ] No console errors; no layout shift on load
