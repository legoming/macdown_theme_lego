#!/usr/bin/env python3
"""Generate native Typora 2 theme packages from a single template and design tokens."""
import json, pathlib, zipfile, tomllib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'src/design.json').read_text(encoding='utf-8'))
CSS=(ROOT/'src/components.css').read_text(encoding='utf-8')
TEMPLATE=(ROOT/'src/theme.toml.in').read_text(encoding='utf-8')
def theme(preset,mode):
    vals={**DATA['presets'][preset], 'NAME':f'Lego {preset.title()} {mode.title()}', 'MODE':mode,
          'VERSION':DATA['version'], 'PALETTE':'\n'.join(f'{k} = {json.dumps(v)}' for k,v in DATA['tokens'][mode].items())}
    result=re.sub(r'@([A-Za-z0-9_-]+)@',lambda m:str(vals[m[1]]),TEMPLATE)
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
