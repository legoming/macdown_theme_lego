#!/usr/bin/env python3
"""Build four deterministic Typora 2 themes from shared design tokens."""
import json, pathlib, zipfile, tomllib
ROOT=pathlib.Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'src/design.json').read_text())
CSS=(ROOT/'src/components.css').read_text()
def theme(preset,mode):
    p=DATA['presets'][preset]; v=DATA['tokens'][mode]
    q=json.dumps
    lines=['#:schema https://docs.typora.io/schema/theme-1.json',f'name = "Lego {preset.title()} {mode.title()}"',f'color-scheme = "{mode}"','author = "legoming"','version = "3.0.0"','css = "theme.css"','', '[vars]',
    'body-font = \'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif\'',
    'heading-font = "$body-font"', 'mono-font = \'"JetBrains Mono", "SFMono-Regular", Consolas, "Liberation Mono", monospace\'',
    f'font-size = {q(p["size"])}',f'line-height = {p["line"]}',f'content-width = {q(p["width"])}',f'paragraph-spacing = {q(p["paragraph"])}','text-align = "left"',
    f'table-font-size = {q(p["table"])}',f'cell-padding = {q(p["cell"])}']
    lines += [f'{k} = {q(val)}' for k,val in v.items()]
    lines += ['', '[elements.headings]','weight = 600','color = "$heading"','line-height = 1.35','align = "left"']
    for i,(size,top,bottom) in enumerate([(p['h1'],32,16),('24px',32,12),('20px',24,12),('17px',20,8),('16px',16,8),('14px',16,8)],1):
        lines += ['',f'[elements.h{i}]',f'size = "{size}"',f'margin = ["{top}px", "{bottom}px"]','rule = "below"' if i==2 else 'rule = "none"']
        if i==2: lines+=['rule-color = "$border"']
    lines += ['','[elements.blockquote]','style = "bar"','bar-width = "3px"','bar-color = "$quote-bar"','color = "$muted"','bg = "$bg"','',
    '[elements.code-block]','style = "flat"','bg = "$code-bg"','color = "$text"','radius = "8px"',f'font-size = "{p["code"]}"','',
    '[elements.inline-code]','bg = "$inline-code-bg"','color = "$text"','radius = "4px"','',
    '[elements.table]','style = "lines"','border = "$border"','header-bg = "$surface"','header-transform = "none"','',
    '[elements.link]','color = "$link"','underline = "always"','',
    '[elements.strong]','color = "$heading"','weight = 650','',
    '[elements.hr]','color = "$border"','thickness = "1px"','',
    '[elements.list]','bullet = "disc"','marker-color = "$muted"','',
    '[chrome]','sidebar-bg = "$surface"','page-bg = "$bg"','text = "$text"','text-muted = "$muted"','divider = "$border"','border = "$border"','accent = "$accent"','hover-bg = "$surface-hover"','tree-selected-bg = "$block-selection"','tree-selected-fg = "$heading"','',
    '[syntax]',f'{mode} = "github-{mode}"']
    result='\n'.join(lines)+'\n'
    tomllib.loads(result)
    return result
def main():
    dist=ROOT/'dist'; dist.mkdir(exist_ok=True)
    for preset in DATA['presets']:
        for mode in DATA['tokens']:
            name=f'lego-{preset}-{mode}-for-v2'
            dest=dist/f'lego-{preset}-{mode}_for_v2.typora-theme'
            with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_STORED) as z:
                for filename,content in [('theme.toml',theme(preset,mode)),('theme.css',CSS)]:
                    info=zipfile.ZipInfo(f'{name}/{filename}',(2026,1,1,0,0,0))
                    z.writestr(info,content)
            with zipfile.ZipFile(dest) as z:
                assert z.testzip() is None
            print(dest.name)
if __name__=='__main__': main()
