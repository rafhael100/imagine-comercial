"""Baixar uma revisão fixada e testar com dados sintéticos. Sem privilégios."""
import hashlib,os,re,sys,subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FILES={
    "analise.css": "e7d1e941ecb3bb766170652fa89a242093614f2fdd01d5e3ea74ecd3b044a76a",
    "analise.html": "a7bc18cd64af60b3f9ca44fed873f06892c2cd5212c8c6e21516a6e0ef3581b6",
    "analise.js": "f30a2846ce8da6ef8e3a0fcc4d9edabc585add6b0fc2a413ef09d7e211097b5a",
    "ensaios.py": "806bfd219c3fa5e39ad6809c12edf8680c9138b191e145625f0b4dd0ec1a9849",
    "head-metadata-attributes.mjs": "eb3c5bf6be4feb95f0e3508eaadd771166ec948a7a4521db48c62277e4144b4e",
    "integrar.py": "93d5d413bbf1764601caec543b47e33e0c6baf2b8d70addb1aa5a1fd38b95e48",
    "portal.py": "1c9f695fc70a3a59a67a35d363431be59bca90c3b5721ca06bd1309a6e75c369",
    "release.py": "bf0f4718615f263a831687337bb8d0289479c31d07eda47d5384a16226ae33f5",
    "resumo.css": "91583a34306035f854bf69287da8c1c1e648b0ec4d252c6d54ac1eb0c2632e0e",
    "resumo.js": "c3780f46d3c08eed52fb363bbeee9a1e111b809453fb2aa765a4521ac5c3c59e",
    "test_browser.cjs": "87bea49d907f7727b00fc90e46ff85282ab040863c29c9c144428dd2cde7467f",
    "test_release.py": "a09df829b26eb27d63c35dfc6df66b18c558a0be409d80fbaf6f869a9a0e24e7",
    "verificar.py": "487b76d6e17eecd2c2a1697cba82ddd208113a4f5475120c07346c002e688d9c",
    "regressao.cjs": "a5601667a10a011a562b773f6d501853249ef9ee7fbca87d032b6860c4040a16"
}


def get(url):
    return subprocess.check_output(['curl','-qfsS','--max-time','25','--max-filesize','5000000',url],timeout=28)


def main():
    rev=sys.argv[1]
    assert sys.flags.isolated and __debug__ and os.geteuid()!=0 and re.fullmatch('[0-9a-f]{40}',rev)
    folder=ROOT/('seo2-'+rev[:10])
    folder.mkdir(mode=0o700,exist_ok=True)
    for path in (ROOT,folder):
        assert path.resolve()==path and path.stat().st_uid==os.geteuid() and not path.stat().st_mode&0o022
    for key,sha in FILES.items():
        path=folder/key
        assert not path.is_symlink()
        if not path.exists():
            base='https://raw.githubusercontent.com/rafhael100/imagine-comercial/'+rev+'/dev/comercial/seo/'
            target=base+'validacao/'+key
            if key=='head-metadata-attributes.mjs':
                target='https://raw.githubusercontent.com/rafhael100/imagine-seo-engine/3ff04c5e11823e46b1594b085c3b0512cd0a1bc3/src/'+key
            if key=='regressao.cjs':target=base+'test_browser.cjs'
            data=get(target)
            assert hashlib.sha256(data).hexdigest()==sha
            with path.open('xb') as f:f.write(data)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    print('Integridade OK',folder.name,flush=True)
    def test(*args,**kw):
        subprocess.run(args,check=True,cwd=folder,timeout=210,**kw)
    test('python3','-B','-m','unittest','test_release')
    for code in ('test_browser.cjs','regressao.cjs','analise.js','resumo.js'):
        test('node','--check',code)
    if 'live' in sys.argv:
        import json
        sys.path.insert(0,str(folder))
        from verificar import public
        live=public()
        env=dict(os.environ,TMPDIR=str(ROOT),QA_DIR=str(folder))
        test('node','test_browser.cjs',input=json.dumps(live,ensure_ascii=False).encode(),env=env)
        test('node','regressao.cjs',input=live['page'].encode(),env=env)
        print('Comercial, Portal e consultas HTTPS verificados',flush=True)


if __name__=='__main__':main()
