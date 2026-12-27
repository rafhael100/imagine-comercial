"""Instalação manual e exclusiva do painel de SEO Dev. Não usar como webhook."""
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
    "ensaios.py": "a929db0e6083271e81aee09d38908d6ebc57187521697246cea5a9b0415943bf",
    "integrar.py": "dc7dc3555b4efefb231ffeedea7e05e7682279f8335f0e0642d2f05952492042",
    "painel.css": "88507bd7578ca6bb0f5d545cbd1e20d0dc4b6f081bccce7f8db2db420e379a1e",
    "painel.js": "a8f21e4f6c81c425d3e29fdd73731d93d2fd9e752ffbc6043da57645bf72a5d1",
    "painel.py": "120256cb735029837a05b8c8766664d4701a8bf5e7c1738a222e245596a4f021",
    "projeto.py": "cfe775535fd50380e4fd01d2b9265f6347da307b8a947ff96cdc62cb66fe7207"
}
ROUTE='/servicos/seo/'


def check_previous(ops,base):
    require(digest(base)=='8134057d1fc5090d21632443a2e04e0524ed3cb3a44d7dc20c4223d3142c7f65',
            'Versão ativa mudou após a homologação anterior')
    folder=check_permissions(ops/'seo2-5417692e0f')
    check=check_permissions(folder/'verificar.py')
    require(digest(check.read_bytes())=='487b76d6e17eecd2c2a1697cba82ddd208113a4f5475120c07346c002e688d9c',
            'Verificador da vitrine divergente')
    ns={'__name__':'verificar_comercial'}
    exec(check.read_text(),ns)
    ns['public'](local=True)


def read_route(path):
    return subprocess.check_output(['curl', '-qfsS', '--max-time', '8', '--noproxy', '*',
                                    '--resolve', HOST+':443:127.0.0.1', 'https://'+HOST+path],
                                   timeout=10)


def check_http(installed):
    page = read_route(ROUTE)
    require(b'data-seo-checks="v2"' in page and b'id="se-review"' in page and b'R$ 240' not in page,
            'Vitrine de SEO divergente')
    site='seo-dev.imaginecomunica.com.br'
    raw=subprocess.check_output(['curl','-qsS','--max-time','8','--noproxy','*','--resolve',site+':443:127.0.0.1',
         '--write-out','%{http_code}','https://'+site+'/via-conta/painel'],timeout=10)
    require(raw[-3:] in (b'303',b'302',b'401',b'403') and b'data-seo-client' not in raw,'Verificar acesso anônimo')
    print('Vitrine SEO OK, painel protegido',raw[-3:].decode(),flush=True)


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
    require(digest((folder/'test_browser.cjs').read_bytes())=='f0c298c7f42f1ea0679e82cb0de68524898ffbc0d5d2c7cb6b6e124b1b1c2edf','Revisar ensaio')
    require(b'data-seo-client' in public and b'cliente@example.test' in public,'Painel ausente')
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
    require(check_permissions(HERE).parent==ops and HERE.name.startswith('seo3-'),'Pasta privada da operação inválida')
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
    backup = ops / 'seo-painel-v3.before'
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
assert "data-seo-client" in summary["vazio"]["html"]

print('###SEO-HTML###'+json.dumps(summary,ensure_ascii=False),end='')
"""
        else:
            script += """assert 'id="seo-v1"' in h and 'data-seo-checks' in h and 'seo-review-dev' in g['PAGE80'] and 'SeoClienteDev' not in g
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
            browser_test(probe.stdout.partition(b'###SEO-HTML###')[2])
            print('Projetos, versões, escopos, 30 URLs e fluxo editorial OK',flush=True)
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
        print('Painel de SEO Dev OK' if action == 'apply' else 'Versão anterior OK')


if __name__ == '__main__':
    try:
        release(sys.argv[1], Path('/var/lib/imagine-ops'), Path('/etc/imagine-marketing56/active'))
    except Exception as e:
        print(type(e).__name__, str(e)[:120] if type(e) in (RuntimeError, ValueError) else 'Conferir ambiente Dev')
        sys.exit(1)
