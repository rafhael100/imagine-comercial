"""Instalação manual e exclusiva do painel de Sites Dev. Não usar como webhook."""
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
    "ensaios.py": "d3aee6f0ede4d7df0ace4dabe66d05f0e65dc5a7c7585e6cc0a212aaab50d28c",
    "integrar.py": "21072373b00ef5c9709920d4b4c2f4fd1a6b76a0d5902881e223b58e38cea1c6",
    "painel.css": "ade3de485d206bcaced984b0cb808ae847bb6d514fed0d8de8f48be1f6231d19",
    "painel.js": "fe21c80ea82907c3a7edae63cb94917f0959861fdd7ed50d847aeb92feffee38",
    "painel.py": "1239893d974a367548cdfd7bed93933fcd21ecbe8c59631f1a8cc97f7466d7c9",
    "privacidade.py": "e1d5f2e0283c6bce9c050068b5b5a721d0dbbfaa3b8cf52a3a76f9b228720ba9",
    "projeto.py": "9b4cab1cf4d4c6e677e634f2dbcd92a6bd7123ae26d730f88000775200506508"
}
ROUTE='/servicos/seo/'


def check_previous(ops,base):
    # Recompõe exatamente o artefato anterior, sem confiar só no nome da versão.
    folder=check_permissions(ops/'seo3-a32c29e7c8')
    previous=check_permissions(folder/'release.py')
    require(digest(previous.read_bytes())=='e906e8d2ddc1051b0d99bc3a46c0fcf9193e71b4e46ba8473e5bc1f9ae53111a',
            'Verificador anterior divergente')
    ns={'__file__':str(previous),'__name__':'qa_anterior'}
    exec(previous.read_text(),ns)
    for name,expected in ns['FILES'].items():
        require(digest(check_permissions(folder/name).read_bytes())==expected,'Conferir pacote do SEO')
    raw=check_permissions(ops/'seo-painel-v3.before').read_bytes()
    ns['check_previous'](ops,raw)
    helper={'__file__':str(folder/'integrar.py'),'__name__':'base_seo3'}
    exec((folder/'integrar.py').read_text(),helper)
    require(helper['integrar'](raw)==base,'A Conta mudou desde a revisão do SEO. Revalidar.')


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route(ROUTE)
    require(b'data-seo-checks="v2"' in page and b'id="se-review"' in page and b'R$ 240' not in page,
            'Vitrine de SEO divergente')
    for site in ('sites-dev.imaginecomunica.com.br','seo-dev.imaginecomunica.com.br'):
        raw=subprocess.check_output(['curl','-qsS','--max-time','8','--noproxy','*','--resolve',site+':443:127.0.0.1',
             '--write-out','%{http_code}','https://'+site+'/via-conta/painel'],timeout=10)
        require(raw[-3:] in (b'303',b'302',b'401',b'403') and b'data-seo-client' not in raw and b'data-sites-client' not in raw,'Verificar acesso anônimo')
        print(site,'protegido',raw[-3:].decode(),flush=True)


def browser_test(public):
    """Somente dados sintéticos de testes locais. O processo do navegador não herda privilégios."""
    import pwd
    user=pwd.getpwnam('rafhael')
    require(len(sys.argv)==3,'Informe a pasta do ensaio')
    folder=Path(sys.argv[2])
    require(folder.is_absolute() and folder.resolve()==folder and folder.name==HERE.name
            and folder.parent.parent==Path('/tmp'),'Verifique a pasta de ensaio')
    for p in (folder.parent,folder,folder/'test_browser.cjs'):
        require(p.resolve()==p and p.stat().st_uid==user.pw_uid and not p.stat().st_mode&0o022,
                'Verifique o ensaio sem privilégios')
    require(digest((folder/'test_browser.cjs').read_bytes())=='f56b1c0b7abf96fd6dc11cabd835de72bec4a6ed2b3d96c97bd239936d90f6af','Revisar ensaio')
    require(b'data-sites-client' in public and b'cliente@example.test' in public,'Painel ausente')
    node=user.pw_dir+'/.nvm/versions/node/v22.23.5/bin'
    for test,content in [('test_browser.cjs',public)]:
        qa=subprocess.run(['runuser','-u',user.pw_name,'--','env','-i','HOME='+user.pw_dir,
                           'PATH='+node+':/usr/bin:/bin','TMPDIR='+str(folder.parent),'QA_DIR='+str(folder),
                           'LANG=C.UTF-8','node',str(folder/test)],
                           cwd='/tmp',input=content,timeout=240)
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
    require(check_permissions(HERE).parent==ops and HERE.name.startswith('sites4-'),'Pasta privada da operação inválida')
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
    from integrar import integrar
    # Reutiliza as primitivas locais de substituição, restart e saúde da Conta.
    # Exclui a entrada de execução da R106. Não chama o instalador nem o WhatsApp.
    ns = {'__file__': str(old), '__name__':'qa_seo'}
    pre, sep, _ = old.read_text().rpartition("with (x.D/'lock').open")
    require(sep and 'def new106(' in pre, 'Base de operações incompatível')
    exec(pre, ns)
    x = ns['x']
    path = x.code
    require(path.is_file() and path.resolve() == path and path.stat().st_nlink == 1, 'Arquivo ativo inválido')
    backup = ops / 'sites-painel-v4.before'
    with (x.D/'lock').open('a') as lock, (ops/'cliente52/qa/lock').open('a') as qa:
        for fd in (lock, qa):
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = path.read_bytes()
        base = check_permissions(backup).read_bytes() if backup.exists() else active
        require(b'def centralAdminDev(' in base and b'def render25(' in base and b'R106' in base and b'def site81(path,nonce):' in base, 'Base Dev não reconhecida')
        check_previous(ops,base)
        updated = integrar(base)
        require(active in (base,updated),'Base mudou desde o backup')
        installed = active == updated
        print('Base',digest(base),'candidato',digest(updated),flush=True)
        if installed:
            require(backup.exists() and check_permissions(backup).read_bytes()==base,'Cópia anterior inválida')
        if action != 'back':
            check_http(installed)
        if action!='verify' and installed==(action!='back'):
            require(action!='verify' or installed,'Ainda não instalado')
            print('Dev conferido, sem alterações')
            return
        if action=='verify':
            require(installed,'Ainda não instalado')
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
import json
"""
            script += (HERE/'ensaios.py').read_text()+'\n'
            script += """summary=exercise(g)
assert "data-sites-client" in summary["vazio"]["html"]

print('###SITES-HTML###'+json.dumps(summary,ensure_ascii=False),end='')
"""
        else:
            script += """assert 'id="seo-v1"' in h and 'data-seo-checks' in h and 'seo-review-dev' in g['PAGE80'] and 'SeoClienteDev' in g and 'SitesClienteDev' not in g
"""
        probe = subprocess.run(['runuser','-u','imagine-conta21','-g','www-data','-G','imagine-conta21',
                                '--','python3','-IBu','-'],input=script.encode(),capture_output=True,timeout=60)
        if probe.returncode:
            import re
            lines = re.findall(rb'File "<(?:stdin|string)>", line ([0-9]+)',probe.stderr)
            print('Ensaio, linhas',[int(i) for i in lines[-5:]])
            errors=re.findall(rb'^([A-Za-z]+Error):?',probe.stderr,re.M)
            print('Categoria de erro',errors[-1:] if errors else '-')
            raise RuntimeError('Ensaio local da Conta falhou')
        if action!='back':
            browser_test(probe.stdout.partition(b'###SITES-HTML###')[2])
            print('Sites, versões, aprovações, escopos, arquivos e SEO OK',flush=True)
        if action=='verify':
            print('Instalação e ensaios isolados conferidos')
            return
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
        print('Painel de Sites Dev OK' if action == 'apply' else 'Versão anterior OK')


if __name__ == '__main__':
    try:
        release(sys.argv[1], Path('/var/lib/imagine-ops'), Path('/etc/imagine-marketing56/active'))
    except Exception as e:
        print(type(e).__name__, str(e)[:120] if type(e) in (RuntimeError, ValueError) else 'Conferir ambiente Dev')
        sys.exit(1)
