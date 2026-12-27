"""Baixar uma revisão fixada e testar com dados sintéticos. Sem privilégios."""
import hashlib,os,re,sys,subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FILES={
    "banner.html": "8352dc1ed012618d194425156d898907ba55a449c554cd94bfbe99a953d6a4a2",
    "beneficios.html": "50e402971a3f7b79173acdba4efcbc578a9b408cc7ce6c7cd1f7385fa17771bb",
    "catalog.json": "cf9789985a1c61b95653385c246d7e876f1a91861c8d4b91bcdf0def481a18bb",
    "escopo.html": "61fb8675883dfe524d7927eddfdf464bc81e096b8d39e95431698345bed298c4",
    "guide.js": "2a799a17298da24a210c0f7a72f0cb20168601509ab81beda05f1668a18e04f5",
    "integrate.py": "780dd251dd790ecd48fb93defd9a2c00c5e34159c58afe953721039b5ab1dc71",
    "perguntas.html": "bcf7df2fd9859c237587a28d41fb32c95e5a70cc0e1d2c925c68547bc7aecd2c",
    "release.py": "1f63a8be4bf2f3f67976dd75f1aa12baf8f1d8add4e7c33c662498e1915184de",
    "seo.css": "fefc7d1db0aaa6212346e2846f78287b799ce4da6439d14207b7b3a5e9022380",
    "seo.js": "4e1dd1d387d10456cf54846a5681606c4a1a2bdaddce112a681d1669e569cd1e",
    "simulador.html": "514bef67da9e44ce6fd83584b37be9d6c15e0bf06636a075a90f7f9872e44fa2",
    "test_browser.cjs": "a5601667a10a011a562b773f6d501853249ef9ee7fbca87d032b6860c4040a16",
    "test_costs.cjs": "d566dbad0e668a3a2e2d4771d8a84d991f3eeda721aa3d0e5cba10c9e46ec359",
    "test_dev.py": "b7691bea86177283d34e1084d551abe34d94b1f3b018826545f763f03c527b00",
    "test_release.py": "65bb0e040aa60bb493e60b3149075a60a34f2f141c8439d888eef8e481e6488b",
    "view.py": "d4a282ded2c98705ea524873cc6ab096fbc2175765e962b9d750d609060fff26"
}


def get(url):
    return subprocess.check_output(['curl','-qfsS','--max-time','25','--max-filesize','5000000',url],timeout=28)


def main():
    rev=sys.argv[1]
    assert sys.flags.isolated and __debug__ and os.geteuid()!=0 and re.fullmatch('[0-9a-f]{40}',rev)
    folder=ROOT/('seo-'+rev[:10])
    folder.mkdir(mode=0o700,exist_ok=True)
    for path in (ROOT,folder):
        assert path.resolve()==path and path.stat().st_uid==os.geteuid() and not path.stat().st_mode&0o022
    for key,sha in FILES.items():
        path=folder/key
        assert not path.is_symlink()
        if not path.exists():
            data=get('https://raw.githubusercontent.com/rafhael100/imagine-comercial/'+rev+'/dev/comercial/seo/'+key)
            assert hashlib.sha256(data).hexdigest()==sha
            with path.open('xb') as f:f.write(data)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    print('Integridade OK',folder.name,flush=True)
    def test(*args,**kw):
        subprocess.run(args,check=True,cwd=folder,timeout=210,**kw)
    test('node','test_costs.cjs')
    test('python3','-B','-m','unittest','test_dev','test_release')
    if 'live' in sys.argv:
        page=get('https://comercial-dev.imaginecomunica.com.br/servicos/seo/')
        assert b'data-seo="comercial-v1"' in page
        test('node','test_browser.cjs',input=page,env=dict(os.environ,TMPDIR=str(ROOT),QA_DIR=str(folder)))
        print('Página HTTPS verificada',flush=True)


if __name__=='__main__':main()
