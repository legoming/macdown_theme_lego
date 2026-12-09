# GitHub2 Lego for Typora 2 — v2.2.1

Native Typora 2 themes converted from the original MacDown GitHub2 design. Four independent themes are available: Technical Light/Dark and Reading Light/Dark.

| Variant | Installer | Look |
|---|---|---|
| Technical Light | `github2-lego-technical_for_v2.typora-theme` | Centered H1, technical-document layout |
| Technical Dark | `github2-lego-technical-dark_for_v2.typora-theme` | Slate dark palette for engineering documents |
| Reading Light | `github2-lego-reading_for_v2.typora-theme` | Left-aligned headings, calm long-form reading |
| Reading Dark | `github2-lego-reading-dark_for_v2.typora-theme` | Softer dark palette for extended reading |

Install via **Typora 2 → Settings → View → Install from Local File…** and choose a `.typora-theme` package. Alternatively, copy the matching source folder into the Themes directory.

## v2.2.1 — responsive table correction

Tables now use content-driven automatic column sizing inside the writing column:

- The table width is explicitly constrained to 100% of the available content width, overriding intrinsic or inline width.
- Column widths adapt to cell content and available space with `table-layout: auto`, rather than fixed equal columns.
- Cells, links, URLs and inline code wrap when needed, including long unbroken identifiers.
- No horizontal-scroll layout is introduced; the complete table remains within the page width.

This corrects the earlier v2.2 behavior where a table could still become wider than the document or force horizontal scrolling.

## Other v2.2 fixes retained

1. **TOC spacing:** the green accent is a real inline-start border with inner spacing.
2. **Blockquotes:** vertical breathing room above and below quote content.
3. **Code blocks:** soft filled background with no visible border or outline; Shiki highlighting remains native to Typora 2.
4. **Dark variants:** dedicated dark palettes for page/window, code, table, quote, TOC, alerts and custom tags.

Technical heading numbering remains compatible with Typora 2's **View → Auto Numbering**; it avoids virtualized cross-block CSS counters.

The actual Typora desktop app is not available in this environment. The CSS and package structure have been checked, but final visual acceptance should still be performed in Typora 2.

Reference: https://docs.typora.io/extensions/themes


### v2.2.2 table follow-up

Constrain table wrappers and actual tables to the writing column, reset explicit column widths, and wrap nested cell text. Automatic column allocation remains enabled; no horizontal scrolling workaround. Native Typora visual validation is pending.


### v2.2.3 column readability

Add a responsive minimum cell width, up to 7ch, scaled down for narrow windows and tables with many columns. Preserve automatic column allocation and wrapping. Very dense tables may still require a wider editor; native visual validation is pending.
