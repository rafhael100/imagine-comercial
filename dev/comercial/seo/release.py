"""Instalação manual e exclusiva do Comercial Dev. Não usar como webhook."""
import fcntl
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
PERFORMANCE = '/servicos/anuncios-patrocinados/'
SOCIAL = '/servicos/gestao-de-redes-sociais/'
HOST = 'comercial-dev.imaginecomunica.com.br'
R106 = '6431db7c54c4a6cb219bbf9f2bebb16cece5eeb53387aba8e1014924021e513d'


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def check_permissions(path):
    require(path.resolve() == path and path.stat().st_uid == 0 and not path.stat().st_mode & 0o022,
            'Caminho não confiável')
    return path


def digest(b):
    return hashlib.sha256(b).hexdigest()


FILES = {
    "banner.html": "8352dc1ed012618d194425156d898907ba55a449c554cd94bfbe99a953d6a4a2",
    "beneficios.html": "50e402971a3f7b79173acdba4efcbc578a9b408cc7ce6c7cd1f7385fa17771bb",
    "catalog.json": "cf9789985a1c61b95653385c246d7e876f1a91861c8d4b91bcdf0def481a18bb",
    "escopo.html": "61fb8675883dfe524d7927eddfdf464bc81e096b8d39e95431698345bed298c4",
    "guide.js": "2a799a17298da24a210c0f7a72f0cb20168601509ab81beda05f1668a18e04f5",
    "integrate.py": "780dd251dd790ecd48fb93defd9a2c00c5e34159c58afe953721039b5ab1dc71",
    "perguntas.html": "bcf7df2fd9859c237587a28d41fb32c95e5a70cc0e1d2c925c68547bc7aecd2c",
    "seo.css": "fefc7d1db0aaa6212346e2846f78287b799ce4da6439d14207b7b3a5e9022380",
    "seo.js": "4e1dd1d387d10456cf54846a5681606c4a1a2bdaddce112a681d1669e569cd1e",
    "simulador.html": "514bef67da9e44ce6fd83584b37be9d6c15e0bf06636a075a90f7f9872e44fa2",
    "view.py": "d4a282ded2c98705ea524873cc6ab096fbc2175765e962b9d750d609060fff26"
}
ADMIN = '92323c214bae0094b816d1bd697633a7dc08e4781301f505b07a6ec172853f7d'
MARK = b'data-seo="comercial-v1"'
ROUTE = '/servicos/seo/'


def check_previous(ops, base):
    """Recompõe em memória a versão instalada da Conta. Não roda os comandos de publicação anteriores."""
    folder = check_permissions(ops/'etapas-178816180f')
    prev = check_permissions(folder/'instalar.py')
    src = prev.read_bytes()
    require(digest(src)==ADMIN,'Verifique a referência do Admin')
    ns = {'__file__':str(prev),'__name__':'admin_reference'}
    exec(src,ns)
    for name,sha in ns['FILES'].items():
        ns['checked'](folder/name,sha)
    _,_,previous = ns['previous']()
    require(check_permissions(ops/'admin-etapas-api.before').read_bytes()==previous,'Revisar backup anterior')
    mod = {'__file__':str(folder/'montar.py'),'__name__':'etapas_build'}
    exec(ns['checked'](folder/'montar.py',ns['FILES']['montar.py']),mod)
    require(mod['integrar'](previous)==base,'A Conta mudou após a entrada em duas etapas')


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route(ROUTE)
    require((MARK in page)==installed and b'id="mainnav"' in page and b'id="launch84"' in page and
            b'id="cart"' in page, 'Rota ou cabeçalho de SEO divergente')
    if installed:
        require(page.count(b'data-se-plan="')==3 and b'id="se-review"' in page and
                b'id="choose"' not in page and b'R$ 490' in page and b'R$ 240' not in page,
                'Confira o catálogo e o simulador')
    else:
        require(b'id="choose"' in page and b'data-key="seo"' in page,'Oferta anterior desconhecida')
    for url,marker in (('/servicos/imagine-crm/',b'data-crm='),(SOCIAL,b'data-social='),
                       (PERFORMANCE,b'data-performance='),('/servicos/imagine-whatsapp/',b'data-whatsapp='),
                       ('/',b'id="mainnav"'),('/comparar-solucoes/',b'id="mainnav"')):
        other=read_route(url)
        require(marker in other and MARK not in other,'Outra vitrine divergente '+url)
        if installed and marker==b'id="mainnav"':
            require(b'R$ 399' in other and b'R$ 240' not in other,'Revisar preço em '+url)
    print('HTTPS SEO, início, comparação, WhatsApp, CRM, Social e Performance OK',flush=True)


def browser_test(public):
    """Somente conteúdo comercial público. O processo do navegador não herda privilégios."""
    import pwd
    user=pwd.getpwnam('rafhael')
    require(len(sys.argv)==3,'Informe a pasta do ensaio')
    folder=Path(sys.argv[2])
    require(folder.is_absolute() and folder.resolve()==folder and folder.name==HERE.name
            and folder.parent.parent==Path('/tmp'),'Verifique a pasta de ensaio')
    for p in (folder.parent,folder,folder/'test_browser.cjs'):
        require(p.resolve()==p and p.stat().st_uid==user.pw_uid and not p.stat().st_mode&0o022,
                'Verifique o ensaio sem privilégios')
    require(digest((folder/'test_browser.cjs').read_bytes())=='a5601667a10a011a562b773f6d501853249ef9ee7fbca87d032b6860c4040a16','Revisar teste de navegador')
    require(b'<html' in public and MARK in public,'Renderização ausente')
    node=user.pw_dir+'/.nvm/versions/node/v22.23.5/bin'
    qa=subprocess.run(['runuser','-u',user.pw_name,'--','env','-i','HOME='+user.pw_dir,
                       'PATH='+node+':/usr/bin:/bin','TMPDIR='+str(folder.parent),'QA_DIR='+str(folder),
                       'LANG=C.UTF-8','node',str(folder/'test_browser.cjs')],
                       cwd='/tmp',input=public,timeout=210)
    require(qa.returncode==0,'Navegador não aprovou o candidato')


def transition(active, target, installed, read, write, restart, health, check):
    require(read() == active, 'O serviço mudou durante o ensaio')
    try:
        write(target)
        restart()
        health()
        check(installed)
        require(read() == target, 'Arquivo ativo divergente')
    except BaseException:
        if read() == target:
            write(active)
            restart()
            health()
            check(not installed)
            require(read() == active, 'Reversão incompleta')
            print('Base anterior restaurada e verificada')
        raise


def release(action, ops, env_flag):
    require(sys.flags.isolated and __debug__ and os.geteuid() == 0, 'Use python3 -IB como administrador no Dev')
    require(action in ('plan', 'apply', 'verify', 'back'), 'Escolha plan, apply, verify ou back')
    os.umask(0o077)
    check_permissions(ops)
    require(check_permissions(HERE).parent==ops and HERE.name.startswith('seo-'),'Pasta privada da operação inválida')
    require(not (HERE/'__pycache__').exists() and not any(p.is_dir() for p in HERE.iterdir()),'Subpasta inesperada')
    check_permissions(ops/'cliente106')
    old = check_permissions(ops/'cliente106/release106.py')
    require(digest(old.read_bytes()) == R106, 'Instalador local não reconhecido')
    def dev():
        require(check_permissions(env_flag).read_text().strip() == 'dev', 'Somente Dev')
    dev()
    for name,expected in FILES.items():
        require(digest(check_permissions(HERE/name).read_bytes()) == expected,'Pacote alterado '+name)
    sys.path.insert(0, str(HERE))
    from integrate import integrate
    # Reutiliza as primitivas locais de substituição, restart e saúde da Conta.
    # Exclui a entrada de execução da R106. Não chama o instalador nem o WhatsApp.
    ns = {'__file__': str(old), '__name__':'qa_seo'}
    pre, sep, _ = old.read_text().rpartition("with (x.D/'lock').open")
    require(sep and 'def new106(' in pre, 'Base de operações incompatível')
    exec(pre, ns)
    x = ns['x']
    path = x.code
    require(path.is_file() and path.resolve() == path and path.stat().st_nlink == 1, 'Arquivo ativo inválido')
    backup = ops / 'seo-v1.before'
    with (x.D/'lock').open('a') as lock, (ops/'cliente52/qa/lock').open('a') as qa:
        for fd in (lock, qa):
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = path.read_bytes()
        base = check_permissions(backup).read_bytes() if backup.exists() else active
        require(b'def centralAdminDev(' in base and b'def render25(' in base and b'R106' in base and b'def site81(path,nonce):' in base, 'Base Dev não reconhecida')
        check_previous(ops,base)
        updated = integrate(base)
        require(active in (base,updated),'Base mudou desde o backup')
        installed = active == updated
        print('Base',digest(base),'candidato',digest(updated),flush=True)
        if installed:
            require(backup.exists() and check_permissions(backup).read_bytes()==base,'Cópia anterior inválida')
        if action != 'back':
            check_http(installed)
        if action=='verify' or installed==(action!='back'):
            require(action!='verify' or installed,'Ainda não instalado')
            print('Dev conferido, sem alterações')
            return
        target = base if action=='back' else updated
        x.verify(target.decode())
        # Renderiza com o mesmo usuário do serviço. Sem requisições autenticadas.
        script = "g={'__name__':'qa'}\nexec("+repr(target.decode())+",g)\n"
        script += """assert not g['PROD56'] and g['ENV56']=='dev'
assert 'data-avisos="R106"' in g['PAGE80']
assert 'function chat25()' in g['PAGE74']
assert 'professionalsPilot' in g and '(s.budget??0)/100' in g['TEMPLATE25']
assert 'openPanel24' in g and 'deniedEntryDev' in g
assert 'adminFormDev' in g['ADMIN79'] and 'adminFormDev' not in g['TEMPLATE25']
assert 'imQueueGuide' in g['agentView2612']
for path,mark in (('imagine-crm','data-crm='),('gestao-de-redes-sociais','data-social='),
                  ('anuncios-patrocinados','data-performance='),('imagine-whatsapp','whatsapp-837-v019')):
    other=g['site81']('/servicos/'+path+'/','check')
    assert mark in other and 'id="seo-v1"' not in other
h=g['site81']('/servicos/seo/','check')
assert 'id="mainnav"' in h and 'id="launch84"' in h
"""
        if action != 'back':
            script += """assert 'id="seo-v1"' in h and 'id="choose"' not in h
assert 'seo_v1' not in g['catalog80']()['seo']
assert h.count('data-se-plan="')==3 and h.count('data-se-extra="')==6
for path in ('/','/comparar-solucoes/','/servicos/','/servicos/seo/'):
    body=g['site81'](path,'check')
    assert 'R$ 399' in body and 'R$ 240' not in body and '/*SEO_DATA*/' not in body
print('###SEO-HTML###'+h,end='')
"""
        else:
            script += """assert 'id="choose"' in h and 'id="seo-v1"' not in h
"""
        probe = subprocess.run(['runuser','-u','imagine-conta21','-g','www-data','-G','imagine-conta21',
                                '--','python3','-IBu','-'],input=script.encode(),capture_output=True,timeout=60)
        if probe.returncode:
            import re
            lines = re.findall(rb'File "<(?:stdin|string)>", line ([0-9]+)',probe.stderr)
            print('Ensaio, linhas',[int(i) for i in lines[-5:]])
            raise RuntimeError('Ensaio local da Conta falhou')
        if action!='back':
            browser_test(probe.stdout.partition(b'###SEO-HTML###')[2])
        if action == 'plan':
            print('Plano validado, sem instalação')
            return
        dev()
        if not backup.exists():
            with backup.open('xb') as stream:
                stream.write(base)
                stream.flush()
                os.fsync(stream.fileno())
        require(check_permissions(backup).read_bytes() == base, 'Falha ao conferir backup')
        print('Backup conferido',backup.name,digest(base),flush=True)
        def health():
            time.sleep(2)
            x.ns['health']()
        def verify_http(expect_latest):
            check_http(expect_latest)
        transition(active, target, action == 'apply', path.read_bytes, lambda data: ns['new106'](path,data),
                   x.ns['restart'], health, verify_http)
        print('Vitrine Dev OK' if action == 'apply' else 'Versão anterior OK')


if __name__ == '__main__':
    try:
        release(sys.argv[1], Path('/var/lib/imagine-ops'), Path('/etc/imagine-marketing56/active'))
    except Exception as e:
        print(type(e).__name__, str(e)[:120] if type(e) in (RuntimeError, ValueError) else 'Conferir ambiente Dev')
        sys.exit(1)
