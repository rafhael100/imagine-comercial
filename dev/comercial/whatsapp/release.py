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
    "catalog.json": "53541218f2de67ea71c9f3dc871dd8c9c2aa91b30d1ee77d234e7b2d64c2d977",
    "central.html": "8e652d2ffcd10cd791c285788a7276a3a532fec03bbc234106756fb10637ed9a",
    "integrate.py": "925465a2a2851f33697169c84be1d39f65295ea49070a25003626b40105d422e",
    "layout.py": "5c5d36c667c9bde27c32ed8e26ddb6764c2025cdd21fa672ae80301e9fff452a",
    "view.py": "7a2b480b24fa598f48bd4f778476917375ad0d4aea16752f130f3156a3cce6b6",
    "whatsapp.css": "ae8e20062698b8339decb241beb0263b9d7b449786d77d439ef296a9267c0aa6",
    "whatsapp.js": "56cc7365d014492e69e36433dc419b271bbbff51b3435255c94bdc762ac055f1"
}
AGENT_INSTALLER = '6f151cd5f3d0949e637c2cd4fac011eb952ad68d6cafc232e3f691946a45eec6'
MARK = b'data-whatsapp="whatsapp-837-v019"'
ROUTE = '/servicos/imagine-whatsapp/'


def check_previous(ops, base):
    """Recompõe somente em memória a referência do piloto de Agentes."""
    root = check_permissions(ops/'aia-8409434')
    old = check_permissions(root/'instalar.py')
    require(digest(old.read_bytes()) == AGENT_INSTALLER, 'Revisar a versão de Agentes')
    pkg = {'__file__':str(old), '__name__':'aia_reference'}
    exec(old.read_bytes(),pkg)
    for name in ('profissionais.py','painel.js'):
        require(digest(check_permissions(root/name).read_bytes())==pkg['SUMS'][name], 'Componente anterior alterado')
    before = check_permissions(ops/'profissionais-v2.before').read_bytes()
    require(pkg['upgrade'](before)==base, 'Conta alterada depois de Agentes')


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route(ROUTE)
    require((MARK in page)==installed and b'id="mainnav"' in page and b'id="launch84"' in page,
            'Rota ou cabeçalho do WhatsApp divergente')
    if installed:
        require(page.count(b'data-w-plan=')==3 and b'id="w-summary"' in page and
                b'id="choose"' not in page and b'@@CRM@@' not in page, 'Simulador incompleto')
    else:
        require(b'id="choose"' in page and b'data-key="whatsapp"' in page,'Oferta anterior desconhecida')
    for url, marker in (('/servicos/imagine-crm/',b'data-crm='),(SOCIAL,b'data-social='),
                        (PERFORMANCE,b'data-performance=')):
        other = read_route(url)
        require(marker in other and MARK not in other,'Outra vitrine divergente '+url)
    print('HTTPS WhatsApp, CRM, Social e Performance OK', flush=True)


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
    check_permissions(HERE)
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
    ns = {'__file__': str(old), '__name__':'qa837'}
    pre, sep, _ = old.read_text().rpartition("with (x.D/'lock').open")
    require(sep and 'def new106(' in pre, 'Base de operações incompatível')
    exec(pre, ns)
    x = ns['x']
    path = x.code
    require(path.is_file() and path.resolve() == path and path.stat().st_nlink == 1, 'Arquivo ativo inválido')
    backup = ops / 'whatsapp837-v019.before'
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
for path,mark in (('/servicos/imagine-crm/','data-crm='),('/servicos/gestao-de-redes-sociais/','data-social='),('/servicos/anuncios-patrocinados/','data-performance=')):
    other=g['site81'](path,'check')
    assert mark in other and 'whatsapp-837-v019' not in other
h=g['site81']('/servicos/imagine-whatsapp/','check')
assert 'id="mainnav"' in h and 'id="launch84"' in h
"""
        if action != 'back':
            script += """assert 'data-whatsapp="whatsapp-837-v019"' in h and 'id="choose"' not in h
assert h.count('data-w-plan=')==3 and h.count('data-w-info=')==27
assert all(x in h for x in ('R$ 790','id="w-summary"','/servicos/agentes-de-ia/','/servicos/imagine-crm/'))
assert not any(x in h for x in ('@@AGENTS@@','@@CRM@@','/*CATALOG837*/'))
"""
        else:
            script += """assert 'id="choose"' in h and 'whatsapp-837-v019' not in h
"""
        probe = subprocess.run(['runuser','-u','imagine-conta21','-g','www-data','-G','imagine-conta21',
                                '--','python3','-IBu','-'],input=script.encode(),capture_output=True,timeout=60)
        require(probe.returncode == 0, 'Ensaio local da Conta falhou')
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
