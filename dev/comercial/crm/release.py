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


def is_previous_banner(active, updated):
    # Só o HTML e CSS da primeira edição de 67c2856 podem ser substituídos.
    # Todo o restante da Conta, inclusive o JS, precisa ser idêntico.
    key, stop = b'CRM677_PAGE = ', b'CRM677_JS = '
    if any(code.count(key) != 1 or code.count(stop) != 1 for code in (active, updated)):
        return False
    before, _, rest = active.partition(key)
    html_css, _, after = rest.partition(stop)
    return (digest(key + html_css) == 'd188bb6b51d4fff9e36cd6053f247ad96978e232874536ce52da29ca4d937dce'
            and updated.partition(key)[0] == before and updated.partition(stop)[2] == after)


def check_labels():
    page = read_route('/servicos/imagine-crm/')
    for label, value in [('Leads ativos',248), ('Oportunidades',64), ('Conversões',21)]:
        require(f'<small>{label}</small><b>{value}</b>'.encode() in page, 'Indicador divergente')
    require(b'Total inicial estimado' in page, 'Resumo do simulador divergente')


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route('/servicos/imagine-crm/')
    mark=b'data-crm="crm-677-v06"'
    require((mark in page)==installed and page.count(b'id="choose"')==1 and b'id="mainnav"' in page
            and b'id="launch84"' in page and b'R$ 89,00' in page, 'CRM ou pedido divergente')
    if installed:
        require(page.count(b' data-help="')==51 and page.count(b' data-case="')==6 and
                page.count(b' data-choose="')==4 and b'@@group' not in page, 'CRM incompleto')
        require(mark in read_route('/servicos/crm/'), 'Alias divergente')
    require(b'data-social="imagine-social-commercial-2026-12-23-v1"' in read_route(SOCIAL), 'Social #838 ausente')
    for url in (PERFORMANCE,'/calculadora-de-anuncios/'):
        require(b'data-performance="performance-2026-12-23"' in read_route(url), 'Performance #839 ausente')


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
    for line in check_permissions(HERE/'SHA256SUMS').read_text().splitlines():
        h, name = line.split('  ')
        require(Path(name).name == name and digest(check_permissions(HERE/name).read_bytes()) == h, 'Pacote alterado')
    sys.path.insert(0, str(HERE))
    from integrate import integrate
    # Reutiliza as primitivas locais de substituição, restart e saúde da Conta.
    # Exclui a entrada de execução da R106. Não chama o instalador nem o WhatsApp.
    ns = {'__file__': str(old), '__name__':'qa677'}
    pre, sep, _ = old.read_text().rpartition("with (x.D/'lock').open")
    require(sep and 'def new106(' in pre, 'Base de operações incompatível')
    exec(pre, ns)
    x = ns['x']
    path = x.code
    require(path.is_file() and path.resolve() == path and path.stat().st_nlink == 1, 'Arquivo ativo inválido')
    backup = ops / 'crm677.before'
    with (x.D/'lock').open('a') as lock, (ops/'cliente52/qa/lock').open('a') as qa:
        for fd in (lock, qa):
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = path.read_bytes()
        base = check_permissions(backup).read_bytes() if backup.exists() else active
        require(b'def centralAdminDev(' in base and b'def render25(' in base and b'R106' in base and b'def site81(path,nonce):' in base, 'Base Dev não reconhecida')
        updated = integrate(base)
        upgrade = backup.exists() and is_previous_banner(active, updated)
        require(active in (base, updated) or upgrade, 'Base mudou desde o backup')
        require(not upgrade or action in ('plan', 'apply'), 'Use o instalador da versão ativa')
        installed = active == updated
        print('Base',digest(base),'candidato',digest(updated),flush=True)
        check_http(installed or upgrade)
        if installed:
            check_labels()
        if action == 'verify' or installed == (action != 'back'):
            require(action != 'verify' or installed, 'Ainda não instalado')
            print('Dev conferido, sem alterações')
            return
        target = base if action == 'back' else updated
        x.verify(target.decode())
        # Teste sem iniciar servidor, workers, login ou pedidos.
        script = "g={'__name__':'qa'}\nexec("+repr(target.decode())+",g)\n"
        script += """assert not g['PROD56'] and g['ENV56']=='dev'
assert 'data-avisos="R106"' in g['PAGE80']
assert len(g['catalog80']())==9
assert 'id="choose"' in g['site81']('/servicos/imagine-crm/', 'check')
assert 'data-social=' in g['site81']('/servicos/gestao-de-redes-sociais/','check')
assert 'function imagineInbox(' in g['ADMIN79']
assert 'function chat25()' in g['PAGE74']
h=g['site81']('/servicos/anuncios-patrocinados/', 'check')
assert 'id="launch84"' in h and 'id="mainnav"' in h
"""
        script += "assert 'data-performance=' in h and ('data-crm=' in g['site81']('/servicos/imagine-crm/','check')) == "+repr(action != 'back')+"\n"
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
        if upgrade:
            previous = ops / 'crm677.banner.before'
            if not previous.exists():
                with previous.open('xb') as stream:
                    stream.write(active)
                    stream.flush()
                    os.fsync(stream.fileno())
            require(check_permissions(previous).read_bytes() == active, 'Backup do banner divergente')
        def health():
            time.sleep(2)
            x.ns['health']()
        def verify_http(expect_latest):
            check_http(expect_latest or upgrade)
            if expect_latest:
                check_labels()
        transition(active, target, action == 'apply', path.read_bytes, lambda data: ns['new106'](path,data),
                   x.ns['restart'], health, verify_http)
        print('Vitrine Dev OK' if action == 'apply' else 'Versão anterior OK')


if __name__ == '__main__':
    try:
        release(sys.argv[1], Path('/var/lib/imagine-ops'), Path('/etc/imagine-marketing56/active'))
    except Exception as e:
        print(type(e).__name__, str(e)[:120] if type(e) in (RuntimeError, ValueError) else 'Conferir ambiente Dev')
        sys.exit(1)
