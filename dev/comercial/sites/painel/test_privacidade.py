"""Testes de privacidade sem Conta, servidor ou credenciais."""
from collections import defaultdict
from html import escape as E
from pathlib import Path
import json, re, sys, unittest
from copy import deepcopy

class SeoClienteDev:
    icons=defaultdict(str)
    icon=a=field=tick=form=select=download=link=None

for src in ('privacidade.py','projeto.py','painel.py'):
    exec(compile(Path(__file__).with_name(src).read_text(),src,'exec'))

scope=('conta-teste','usuario-teste','sites')
def config(kind,mode='essenciais'):
    privacy=dict(priv_owner='Ateliê fictício',priv_email='dados@loja.example.test',priv_use='Leitura sem envio',
                 priv_share='Sem terceiros',priv_keep='Sem retenção de mensagens',priv_mode=mode)
    c=dict(kind=kind,domain='loja.example.test',name='Ateliê',privacy=privacy,pages=[])
    for title in (['Início','Serviços','Contato'] if kind=='Site completo' else ['Início']):
        c['pages'].append(dict(title=title,headline='Um exemplo',copy='Descrição <script>inativo</script>',
                          cta='Ver oferta',benefits='Texto',form='Nome, e-mail',url='https://loja.example.test/'))
    return c

class Tests(unittest.TestCase):
    def test_invalid(self):
        for key,value in [('priv_owner',''),('priv_email','sem-arroba'),('priv_email','a@b..com'),
                          ('priv_share',''),('priv_mode','outros'),('priv_keep','<script>')]:
            c=config('Onepage')
            c['privacy'][key]=value
            self.assertFalse(SitesPrivacy.check(scope,'p',c,1))
            self.assertNotIn('<script>',SitesPrivacy.footer(c))
        self.assertFalse(SitesPrivacy.current(scope,'p',dict(rev=1,c=c,checked=1)))

    def test_scope(self):
        for kind in SitesTrilhaDev.formats:
            c=config(kind,'leitura')
            d=dict(rev=1,c=c,privacy_review=SitesPrivacy.check(scope,'p',c,1))
            self.assertTrue(SitesPrivacy.current(scope,'p',d))
            for sc,p in [(('outra',*scope[1:]),'p'),(scope,'outro')]:
                self.assertFalse(SitesPrivacy.current(sc,p,d))
            self.assertFalse(SitesPrivacy.current(scope,'p',dict(d,rev=2)))
            changed=deepcopy(d)
            changed['c']['privacy']['priv_email']='contato@loja.example.test'
            self.assertFalse(SitesPrivacy.current(scope,'p',changed))
            c['pages'][-1]['copy']='Outra versão'
            self.assertFalse(SitesPrivacy.current(scope,'p',d))

    def test_missing_footer(self):
        from unittest.mock import patch
        real=SitesClienteDev.sample_for
        def broken(c,p,*args):
            return real(c,p,*args).split('<footer')[0] if p['title']=='Contato' else real(c,p,*args)
        with patch.object(SitesClienteDev,'sample_for',staticmethod(broken)):
            self.assertFalse(SitesPrivacy.check(scope,'p',config('Site completo'),2))

    def test_inert(self):
        for kind in SitesTrilhaDev.formats:
            c=config(kind)
            for p in c['pages']:
                doc=SitesPrivacy.document(scope,'p',c,p)
                self.assertIn('Política de Privacidade',doc)
                self.assertIn('Preferências de cookies',doc)
                for token in ('<script','<form','<iframe','<img','localStorage','conta-teste'):
                    self.assertNotIn(token,doc)

if __name__=='__main__':
    if '--html' in sys.argv:
        docs={}
        for i,kind in enumerate(SitesTrilhaDev.formats):
            for mode in ('leitura','essenciais'):
                c=config(kind,mode)
                for j,p in enumerate(c['pages']):
                    docs[f'/{mode}/{i}/{j}']=SitesPrivacy.document(scope,str(i),c,p)
        print(json.dumps(docs))
    else:unittest.main()
