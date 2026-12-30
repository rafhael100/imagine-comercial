"""Baixar uma revisão fixada e testar com dados sintéticos. Sem privilégios."""
import hashlib,os,re,sys,subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FILES={
    "ensaios.py": "d3aee6f0ede4d7df0ace4dabe66d05f0e65dc5a7c7585e6cc0a212aaab50d28c",
    "integrar.py": "21072373b00ef5c9709920d4b4c2f4fd1a6b76a0d5902881e223b58e38cea1c6",
    "painel.css": "ade3de485d206bcaced984b0cb808ae847bb6d514fed0d8de8f48be1f6231d19",
    "painel.js": "fe21c80ea82907c3a7edae63cb94917f0959861fdd7ed50d847aeb92feffee38",
    "painel.py": "1239893d974a367548cdfd7bed93933fcd21ecbe8c59631f1a8cc97f7466d7c9",
    "privacidade.py": "e1d5f2e0283c6bce9c050068b5b5a721d0dbbfaa3b8cf52a3a76f9b228720ba9",
    "projeto.py": "9b4cab1cf4d4c6e677e634f2dbcd92a6bd7123ae26d730f88000775200506508",
    "release.py": "38706841c741b6198e7e8ead226b64bdbacea31de93a3fa421bbb106f34c2b02",
    "test_browser.cjs": "f56b1c0b7abf96fd6dc11cabd835de72bec4a6ed2b3d96c97bd239936d90f6af",
    "test_privacidade.cjs": "ae9db86ff674a08ac861a521455ef4c04fa2c72c0a0d902f3df883957b525f89",
    "test_privacidade.py": "7ca9beb1b86ceac12fe90b894f3b6dadf2f749b5531ed6e54abdfc3edc0889d2",
    "test_release.py": "84fd60f104e25f762f5c2f49c883ed36a836b29bd5a5b1d9348347942241e753"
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
    test('python3','-B','-m','unittest','test_release','test_privacidade')
    for code in ('painel.js','test_browser.cjs','test_privacidade.cjs'):
        test('node','--check',code)


if __name__=='__main__':main()
