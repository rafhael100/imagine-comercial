"""Ferramenta de ensaio sem privilégios. Nunca executada pelo serviço."""
from pathlib import Path
import os
import sys
import subprocess
import hashlib
import re

URL = 'https://comercial-dev.imaginecomunica.com.br/servicos/imagine-whatsapp/'
HERE = Path(__file__).resolve().parent


def run(*args, **kw):
    return subprocess.run(args, check=True,cwd=HERE, timeout=130, **kw)


def read(url):
    return run('curl','-qfsS','--max-time','20','--max-filesize','3000000',url,stdout=subprocess.PIPE).stdout


if __name__=='__main__':
    assert os.geteuid()!=0 and sys.flags.isolated and __debug__
    rev = sys.argv[1]
    assert re.fullmatch(r'[0-9a-f]{40}',rev)
    root='https://raw.githubusercontent.com/rafhael100/imagine-comercial/'+rev+'/dev/comercial/whatsapp/'
    for row in read(root+'SHA256SUMS').decode().splitlines():
        sha,name=row.split('  ')
        assert re.fullmatch(r'[a-z0-9_]+\.(?:py|cjs|json|js|css|html)',name)
        path=HERE/name
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
            data=read(root+name)
            assert hashlib.sha256(data).hexdigest()==sha
            assert not path.is_symlink()
            path.write_bytes(data)
    run('node','test_costs.cjs')
    run('python3','-B','test_dev.py')
    page = read(URL)
    if 'live' in sys.argv:
        assert b'data-whatsapp="whatsapp-837-v019"' in page
    output=run('python3','-B','test_dev.py','--render',input=page,stdout=subprocess.PIPE)
    run('node','test_browser.cjs',input=output.stdout,env=dict(os.environ,TMPDIR=str(HERE),QA_DIR=str(HERE)))
