# Lego v3.1.0 — Typography Refinement

Native Typora 2 themes, based on one TOML template, shared design tokens and one CSS layer.

| Preset | Width | Body | Line height | Paragraph | H1 / H2 / H3 | Table | Code |
|---|---|---|---|---|---|---|---|
| Engineering | 1080px | 16px | 1.68 | 12px | 32 / 24 / 20px | 14px | 14px |
| Reading | 800px | 17px | 1.8 | 16px | 34 / 26 / 21px | 15px | 14px |

## Principles
- Native heading levels use progressive weight, spacing and line height. Slight negative tracking on H1 only; body tracking remains zero for Chinese/English mixed text.
- Neutral foregrounds, subdued metadata and TOC, subtle code surfaces, distinct semantic alert colors. GitHub Shiki highlighting remains native.
- No online font dependencies; local font fallbacks. User View settings can override theme font size, width and spacing.
- Tables preserve automatic layout, wrap long tokens, and protect short columns with a floor capped at 10ch. Wrapper-based tables use named container query units for the actual available width; direct tables use a viewport/theme-width estimate. Column counting uses the first header row (or first body row if absent), supporting ordinary 1–32-column Markdown tables. Very dense or merged-cell tables and narrow split panes may still wrap heavily or overflow.
- No forced horizontal scrolling on tables. Existing quote and TOC padding overrides remain potential virtualization limitations.
- Existing legacy callout tags are retained; no new nonstandard Markdown syntax.

## Install
Settings → View → Install from Local File…; select a package from dist/. v3.1 replaces v3.0 using the same theme identity; older v2 themes remain separate. The v3.0 release is preserved in Git history (ef00fad16121e96d16dda47be6e5db84b2894570).

## Build and test
Python 3.11+: `python v3/scripts/build.py` then `python v3/scripts/validate.py`. Edit src/design.json, src/theme.toml.in and src/components.css; do not edit generated packages. Tests/regression.md is for native editor acceptance.

Native Typora 2 rendering, scroll virtualization, split panes and export have not been verified. Browser table experiments are illustrative, not a native integration test. Word export does not carry custom CSS.

Official theme contract: https://docs.typora.io/extensions/themes
