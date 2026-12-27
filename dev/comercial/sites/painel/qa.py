"""Baixar uma revisão fixada e testar com dados sintéticos. Sem privilégios."""
import hashlib,os,re,sys,subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FILES={
    "ensaios.py": "fac3f8537688db077d98f0c7ef7f9e4ac22f13065d9081dd759361b7f3c7185f",
    "integrar.py": "51d86f5f2294e8e25c203f6c980601998826309937c565678e8b84818871929d",
    "painel.css": "ade3de485d206bcaced984b0cb808ae847bb6d514fed0d8de8f48be1f6231d19",
    "painel.js": "fe21c80ea82907c3a7edae63cb94917f0959861fdd7ed50d847aeb92feffee38",
    "painel.py": "989a93fe4d0bc2ea10581c56a564f504ee8bbb24ff0779ef0caea7f58beef725",
    "projeto.py": "b2e4961e28039464362c93fd0e11ad809a61e32e079a7c65919122b680c99cb6",
    "release.py": "578e9428e14dc8e4ec567ec682b982eea1a108d4037b037a51ab4e9aae29ea70",
    "test_browser.cjs": "f56b1c0b7abf96fd6dc11cabd835de72bec4a6ed2b3d96c97bd239936d90f6af",
    "test_release.py": "2f9256cd588fcd42cb062043c4d0d0ff917c55462903227899e22b493400d01d"
}


def get(url):
    return subprocess.check_output(['curl','-qfsS','--max-time','25','--max-filesize','5000000',url],timeout=28)


def main():
    rev=sys.argv[1]
    assert sys.flags.isolated and __debug__ and os.geteuid()!=0 and re.fullmatch('[0-9a-f]{40}',rev)
    folder=ROOT/('sites4-'+rev[:10])
    folder.mkdir(mode=0o700,exist_ok=True)
    for path in (ROOT,folder):
        assert path.resolve()==path and path.stat().st_uid==os.geteuid() and not path.stat().st_mode&0o022
    for key,sha in FILES.items():
        path=folder/key
        assert not path.is_symlink()
        if not path.exists():
            base='https://raw.githubusercontent.com/rafhael100/imagine-comercial/'+rev+'/dev/comercial/sites/'
            target=base+'painel/'+key
            data=get(target)
            assert hashlib.sha256(data).hexdigest()==sha
            with path.open('xb') as f:f.write(data)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    print('Integridade OK',folder.name,flush=True)
    def test(*args,**kw):
        subprocess.run(args,check=True,cwd=folder,timeout=210,**kw)
    test('python3','-B','-m','unittest','test_release')
    for code in ('painel.js','test_browser.cjs'):
        test('node','--check',code)


if __name__=='__main__':main()
