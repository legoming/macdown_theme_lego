# GitHub2 Lego for Typora 2.0 — native themes

The two themes in this folder were converted from the original Typora 1 CSS themes. **Typora 2 does not load a standalone v1 `.css` theme file.** Use a theme folder containing `theme.toml` and optional `theme.css`, or install the `.typora-theme` bundle.

## Download and install

| Theme | Downloadable file | Source folder | Style |
| --- | --- | --- | --- |
| Technical | [`github2-lego-technical_for_v2.typora-theme`](../github2-lego-technical_for_v2.typora-theme) | [`github2-lego-technical-for-v2/`](../github2-lego-technical-for-v2/) | H1 centered, structured headings, grid tables, wide technical code blocks |
| Reading | [`github2-lego-reading_for_v2.typora-theme`](../github2-lego-reading_for_v2.typora-theme) | [`github2-lego-reading-for-v2/`](../github2-lego-reading-for-v2/) | Left-aligned H1, H2 separator, spacious long-form prose |

1. In Typora **2.0 beta**, open **Settings → View → Install from Local File…**.
2. Choose a `*_for_v2.typora-theme` file, accept installation, and select the theme.
3. Alternatively, copy a source folder (`github2-lego-technical-for-v2` or `github2-lego-reading-for-v2`) to the directory opened by **Settings → View → Open Folder** (the `Themes/` directory).
4. To switch, use **Settings → View** or the **Themes** menu.

Unlike Typora 1, **do not just copy a CSS file** to the theme root.

## Key migration notes

- `theme.toml` declares fonts, text width, spacing, heading hierarchy, quote styles, table stripes, code block card backgrounds, and app chrome. `theme.css` only adds safe decoration.
- Code tokens use Typora 2's **Shiki** (`[syntax] light = "github-light"`), not CodeMirror 5 `.cm-*` selectors; fences get one container-level decoration, not a separate card on every line.
- Typora 2 virtualizes long documents, so cross-heading CSS counters can become incorrect. **Technical intentionally does not use CSS heading counters.** For numbered headings, use **View → Auto Numbering**. It writes and maintains the numbering in Markdown and exports correctly. This is a behavioral difference from the v1 Technical theme.
- GitHub-style Alerts are colored with v2 native `alert-*` variables. Legacy MacDown custom HTML tags have lightweight CSS support, but whether these tags render depends on Typora 2's HTML handling. Native Alerts (`> [!NOTE]`, etc.) are more portable.
- Both themes are light themes. Fonts use installed-system fallback stacks; no remote fonts or external assets.
- Typora may still defer syntax rendering for off-screen code blocks; a theme cannot force the editor to highlight ahead of time.
- `theme.css` effects apply to HTML/PDF export, but not all decorations transfer to Word export (which uses the structured TOML values).

## Compatibility / validation

- Target: **Typora 2.0 beta**, native `theme.toml` format (not Typora 1.x).
- TOML parsed with Python `tomllib`; archive structure and CSS syntax checked. This project has not been tested with the actual Typora 2 desktop application.

Reference docs: https://docs.typora.io/extensions/themes · https://docs.typora.io/guide/writing-modes · https://docs.typora.io/guide/themes
