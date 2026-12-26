"""check(snapshot, globals) recebe a base de homologação já com a vitrine Performance."""
from integrate import integrate
import release


def check(snapshot, env):
    exec(snapshot, env)
    render=lambda url: env['site81'](url,'test677').encode()
    saved=release.read_route
    release.read_route=render
    try:
        release.check_http(False)
        paths=['/', '/comparar-solucoes/','/calculadora-de-anuncios/']+[env['path81'](k) for k in env['OFFERS81'] if k!='crm']
        before=[render(p) for p in paths]
        old=env['catalog80'](),env['PAGE80']
        new=integrate(snapshot)
        exec(new,env)
        release.check_http(True)
        release.check_labels()
        assert not release.is_previous_banner(new, new)
        assert [render(p) for p in paths]==before and old==(env['catalog80'](),env['PAGE80'])
        try:
            integrate(new)
        except ValueError:
            pass
        else:
            raise AssertionError('Reaplicação indevida')
        for prod,name in ((True,'prod'),(False,'test')):
            env.update(PROD56=prod,ENV56=name)
            assert b'crm-677-v06' not in render('/servicos/imagine-crm/')
        env.update(PROD56=False,ENV56='dev')
        state=[snapshot]
        def verify(flag):
            if flag: raise RuntimeError('Falha simulada')
        try:
            release.transition(snapshot,new,True,lambda:state[0],lambda b:state.__setitem__(0,b),lambda:None,lambda:None,verify)
        except RuntimeError as e:
            assert str(e)=='Falha simulada' and state[0]==snapshot
        else:
            raise AssertionError('Esperava falha do candidato')
        print('OK CRM, alias, catálogo, Portal, páginas vizinhas, isolamento Dev e reversão')
    finally:
        release.read_route=saved
