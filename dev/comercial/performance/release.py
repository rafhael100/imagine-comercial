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


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route(PERFORMANCE)
    mark = b'data-performance="performance-2026-12-23"'
    require((mark in page) == installed, 'Versão inesperada no HTTPS')
    require(b'id="launch84"' in page and b'id="mainnav"' in page, 'Comercial incompleto')
    if installed:
        for result in (page, read_route('/calculadora-de-anuncios/')):
            require(all(s in result for s in (mark, b'id="pf-total"', b'id="meta-plan"', b'id="google-plan"'))
                    and all(s not in result for s in (b'id="choose"', b'R$ 170', b'Math.max(17000,', b'id="buy"')),
                    'Cálculo ou botão antigo')
        require(page.count(b' data-tip="') == 8 and page.count(b' data-decide="') == 8, 'Página incompleta')
        for path in ('/', '/comparar-solucoes/'):
            listing = read_route(path)
            require(b'R$ 190,00' in listing and b'R$ 170' not in listing and b'R$ 890,00' in listing, 'Oferta divergente')
    require(b'data-social="imagine-social-commercial-2026-12-23-v1"' in read_route(SOCIAL), 'Social #838 ausente')
    require(b'id="choose"' in read_route('/servicos/imagine-crm/'), 'CRM indisponível')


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
    ns = {'__file__': str(old), '__name__':'qa839'}
    pre, sep, _ = old.read_text().rpartition("with (x.D/'lock').open")
    require(sep and 'def new106(' in pre, 'Base de operações incompatível')
    exec(pre, ns)
    x = ns['x']
    path = x.code
    require(path.is_file() and path.resolve() == path and path.stat().st_nlink == 1, 'Arquivo ativo inválido')
    backup = ops / 'performance839.before'
    with (x.D/'lock').open('a') as lock, (ops/'cliente52/qa/lock').open('a') as qa:
        for fd in (lock, qa):
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = path.read_bytes()
        base = check_permissions(backup).read_bytes() if backup.exists() else active
        require(b'def centralAdminDev(' in base and b'def render25(' in base and b'R106' in base and b'def site81(path,nonce):' in base, 'Base Dev não reconhecida')
        updated = integrate(base)
        require(active in (base, updated), 'Base mudou desde o backup')
        installed = active == updated
        print('Base',digest(base),'candidato',digest(updated),flush=True)
        check_http(installed)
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
        script += "assert ('data-performance=' in h) == "+repr(action != 'back')+"\n"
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
        def health():
            time.sleep(2)
            x.ns['health']()
        transition(active, target, action == 'apply', path.read_bytes, lambda data: ns['new106'](path,data),
                   x.ns['restart'], health, check_http)
        print('Vitrine Dev OK' if action == 'apply' else 'Versão anterior OK')


if __name__ == '__main__':
    try:
        release(sys.argv[1], Path('/var/lib/imagine-ops'), Path('/etc/imagine-marketing56/active'))
    except Exception as e:
        print(type(e).__name__, str(e)[:120] if type(e) in (RuntimeError, ValueError) else 'Conferir ambiente Dev')
        sys.exit(1)
