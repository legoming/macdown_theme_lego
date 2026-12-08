# GitHub2 Lego for Typora 2 — v2.2

Native Typora 2 themes converted from the original MacDown GitHub2 design. Four independent themes are available: Technical Light/Dark and Reading Light/Dark.

| Variant | Installer | Look |
|---|---|---|
| Technical Light | `github2-lego-technical_for_v2.typora-theme` | Centered H1, technical-document layout |
| Technical Dark | `github2-lego-technical-dark_for_v2.typora-theme` | Slate dark palette for engineering documents |
| Reading Light | `github2-lego-reading_for_v2.typora-theme` | Left-aligned headings, calm long-form reading |
| Reading Dark | `github2-lego-reading-dark_for_v2.typora-theme` | Softer dark palette for extended reading |

Install via **Typora 2 → Settings → View → Install from Local File…** and choose a `.typora-theme` package. Alternatively, copy the matching source folder into the Themes directory.

## Fixes in v2.2

1. **TOC spacing:** the green accent is now a real inline-start border and the TOC reserves inner spacing, so the first H1/TOC item no longer touches or overlaps the bar.
2. **Table width:** tables use the document column width with fixed layout; long words, URLs and inline code wrap inside cells instead of stretching the page.
3. **Blockquotes:** vertical padding is added above and below quote content.
4. **Code blocks:** a soft filled background with no visible border or outline. Shiki syntax highlighting remains native to Typora 2.
5. **Dark variants:** dedicated dark themes use `color-scheme = "dark"`, `github-dark` syntax and tuned page/window, code, table, quote, TOC, alert and custom-tag colors.

Technical heading numbering remains compatible with Typora 2's **View → Auto Numbering**; it avoids virtualized cross-block CSS counters. The actual Typora desktop app is not available in this environment, so please perform final visual acceptance in Typora 2.

Reference: https://docs.typora.io/extensions/themes
