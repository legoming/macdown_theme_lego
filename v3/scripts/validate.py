import pathlib, zipfile, tomllib, json
from build import theme, CSS, DATA, ROOT
def main():
    for preset in DATA['presets']:
        for mode in DATA['tokens']:
            name=f'lego-{preset}-{mode}'
            p=ROOT/'dist'/f'{name}_for_v2.typora-theme'
            with zipfile.ZipFile(p) as z:
                assert z.testzip() is None
                prefix=f'{name}-for-v2/'
                assert set(z.namelist())=={prefix+'theme.toml',prefix+'theme.css'}
                t=z.read(prefix+'theme.toml').decode()
                assert tomllib.loads(t)==tomllib.loads(theme(preset,mode))
                assert z.read(prefix+'theme.css').decode()==CSS
            print('PASS',name)
    assert CSS.count('{')==CSS.count('}')
    assert 'table-layout:auto!important' in CSS
    assert 'overflow-wrap:anywhere!important' in CSS
    assert 'overflow-x:auto' not in CSS
    print('Static checks passed; native visual acceptance is separate.')
if __name__=='__main__': main()
