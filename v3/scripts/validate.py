"""Static package, typography and WCAG contrast checks (Python 3.11+)."""
import zipfile, tomllib
from build import theme, CSS, DATA, ROOT

def luminance(color):
    v=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    v=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in v]
    return sum(a*b for a,b in zip(v,(.2126,.7152,.0722)))

def contrast(a,b):
    l=sorted([luminance(a),luminance(b)])
    return (l[1]+.05)/(l[0]+.05)

def main():
    for preset in DATA['presets']:
        for mode,v in DATA['tokens'].items():
            name=f'lego-{preset}-{mode}'
            p=ROOT/'dist'/f'{name}_for_v2.typora-theme'
            with zipfile.ZipFile(p) as z:
                assert z.testzip() is None
                prefix=f'{name}-for-v2/'
                assert set(z.namelist())=={prefix+'theme.toml',prefix+'theme.css'}
                t=z.read(prefix+'theme.toml').decode()
                cfg=tomllib.loads(t)
                assert cfg==tomllib.loads(theme(preset,mode))
                assert cfg['version']==DATA['version']
                assert z.read(prefix+'theme.css').decode()==CSS
            for fg,bg in [('text','bg'),('heading','bg'),('muted','bg'),('link','bg'),('text','code-bg'),('inline-code-fg','inline-code-bg'),('muted','toc-bg')]:
                assert contrast(v[fg],v[bg])>=4.5,(mode,fg,bg)
            print('PASS',name)
    assert CSS.count('{')==CSS.count('}')
    assert 'table-layout:auto!important' in CSS
    assert 'overflow-wrap:anywhere!important' in CSS
    assert 'overflow-x:auto' not in CSS
    print('Static checks passed; native visual acceptance is separate.')
if __name__=='__main__': main()
