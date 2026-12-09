# Lego Engineering / Reading v3.0
Independent native Typora 2 themes. Older themes are unchanged.

| Preset | Width | Body | Line height | Table | Code |
|---|---|---|---|---|---|
| Engineering | 1080px | 15.5px | 1.65 | 14px | 13.5px |
| Reading | 840px | 16px | 1.8 | 15px | 14px |

Both presets share neutral light/dark palettes, left-aligned headings without forced numbering, row-rule tables, borderless code blocks, neutral inline code, understated TOC, and native GitHub alerts. Legacy callout tags map to five semantic colors. Legacy custom highlight tags and decorative labels are not recreated.

## Install
Settings → View → Install from Local File…; choose a package in [dist](dist/). Use distinct names to keep v2 installed.

## Build
Python 3.11+: `python v3/scripts/build.py`. Edit src/design.json or src/components.css, not generated packages. Run `python v3/scripts/validate.py`.

## Table policy
Automatic table layout; constrain wrapper and actual table; reset explicit cell/column widths; wrap long tokens; responsive minimum width capped at 9ch, based on viewport, theme content width and detected column count. This is a heuristic, not exact measured available width. Dense tables or unusually narrow panes may still overflow or wrap heavily; no deliberate horizontal-scroll workaround. Actual Typora editor and export checks remain necessary.

## Acceptance
Use tests/regression.md in all four themes at different widths and zooms. Check 2/3/5/8/12 columns, long URLs, code identifiers, alerts, quote spacing, TOC, code and math. Native Typora virtualized layout and exports have not been tested here. CSS overrides for unsupported layout fields may affect virtualized height calculations; Word export does not carry custom CSS.

References: https://docs.typora.io/extensions/themes ; https://docs.typora.io/guide/custom-css ; https://developers.google.com/style
