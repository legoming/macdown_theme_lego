# Lego v3.2.1 — Reading First

Native Typora 2 themes, based on one TOML template, shared design tokens and one CSS layer.

| Preset | Width | Body | Line height | Paragraph | H1 / H2 / H3 | Table | Code |
|---|---|---|---|---|---|---|---|
| Engineering | 920px | 16px | 1.75 | 16px | 30 / 23 / 19px | 14px | 13px |
| Reading | 700px | 17px | 1.85 | 18px | 32 / 24 / 20px | 15px | 13.5px |

## Principles
- Native heading levels use progressive weight, spacing and line height. Zero tracking throughout for mixed Chinese/English text; lighter heading weights, no H2 rules, and larger chapter spacing.
- Neutral white and charcoal, quiet transparent TOC, subtle code surfaces, distinct semantic alert colors. GitHub Shiki highlighting remains native.
- No online font dependencies; local font fallbacks. User View settings can override theme font size, width and spacing.
- Tables preserve automatic layout, wrap long tokens, and protect short columns with a floor capped at 10ch. Wrapper-based tables use named container query units for the actual available width; direct tables use a viewport/theme-width estimate. Column counting uses the first header row (or first body row if absent), supporting ordinary 1–32-column Markdown tables. Very dense or merged-cell tables and narrow split panes may still wrap heavily or overflow.
- No forced horizontal scrolling on tables. Existing quote and TOC padding overrides remain potential virtualization limitations.
- Existing legacy callout tags are retained; no new nonstandard Markdown syntax.

## Install
Settings → View → Install from Local File…; select a package from dist/. v3.2.1 replaces earlier v3 versions using the same theme identity; older v2 themes remain separate. The v3.0 release is preserved in Git history (ef00fad16121e96d16dda47be6e5db84b2894570).

## Build and test
Python 3.11+: `python v3/scripts/build.py` then `python v3/scripts/validate.py`. Edit src/design.json, src/theme.toml.in and src/components.css; do not edit generated packages. Tests/regression.md is for native editor acceptance.

Native Typora 2 rendering, scroll virtualization, split panes and export have not been verified. Browser table experiments are illustrative, not a native integration test. Word export does not carry custom CSS.

Official theme contract: https://docs.typora.io/extensions/themes

## v3.2 notes
Reading-first defaults shorten text measure and soften hierarchy. Code blocks use the native code-block font-size property, now 13px / 13.5px. Inline code font size remains native because the theme schema does not expose an inline-code font-size property. Table sizing logic from v3.1 is unchanged; wide tables may need an editor width override. Personal editor settings may override theme body size and width. Native visual verification remains pending. v3.1 rollback: 50d24b5ac6823c1cff98bc412d5ee44498641ca5.

## v3.2.1
Restore the v3.1 neutral palette (#ffffff / #1c1d20). Keep v3.2 typography, width, spacing and fenced-code font sizes. Inline code has dedicated foreground, fill and border tokens, native element configuration and a scoped decoration fallback excluding fenced code. Actual Typora rendering is pending user acceptance.
