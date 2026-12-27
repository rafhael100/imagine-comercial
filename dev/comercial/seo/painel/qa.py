"""Baixar uma revisão fixada e testar com dados sintéticos. Sem privilégios."""
import hashlib,os,re,sys,subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FILES={
    "ensaios.py": "1d8f99bd150625b7f4220139dda840bc55246d298a46029b9239786b65ac5ffb",
    "integrar.py": "dc7dc3555b4efefb231ffeedea7e05e7682279f8335f0e0642d2f05952492042",
    "painel.css": "88507bd7578ca6bb0f5d545cbd1e20d0dc4b6f081bccce7f8db2db420e379a1e",
    "painel.js": "a8f21e4f6c81c425d3e29fdd73731d93d2fd9e752ffbc6043da57645bf72a5d1",
    "painel.py": "7cbcd73898cd4632b560822d75a8c955fec05f0546e5a4b5ff1b682f63e637d7",
    "projeto.py": "39f6fe2c6f21444a3ce58d99233f6b93d562f686328ec0ebba66b0ed8bc3a709",
    "release.py": "9a42d94b53aeb80aea7dc2b928e2e794c36e665983a7e1623adf14642964e660",
    "test_browser.cjs": "f0c298c7f42f1ea0679e82cb0de68524898ffbc0d5d2c7cb6b6e124b1b1c2edf",
    "test_release.py": "680e808b7b6f33736cf07fa49aaf68a9040b2c4968d7ea36f9f39a73e73fb780"
}


def get(url):
    return subprocess.check_output(['curl','-qfsS','--max-time','25','--max-filesize','5000000',url],timeout=28)


def main():
    rev=sys.argv[1]
    assert sys.flags.isolated and __debug__ and os.geteuid()!=0 and re.fullmatch('[0-9a-f]{40}',rev)
    folder=ROOT/('seo3-'+rev[:10])
    folder.mkdir(mode=0o700,exist_ok=True)
    for path in (ROOT,folder):
        assert path.resolve()==path and path.stat().st_uid==os.geteuid() and not path.stat().st_mode&0o022
    for key,sha in FILES.items():
        path=folder/key
        assert not path.is_symlink()
        if not path.exists():
            base='https://raw.githubusercontent.com/rafhael100/imagine-comercial/'+rev+'/dev/comercial/seo/'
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
