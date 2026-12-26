"""Testes sintéticos. A opção --render monta a resposta para o ensaio de layout."""
from pathlib import Path
import json
import re
import sys
import unittest
from integrate import HERE, ROUTE, components, integrate
from layout import SECTIONS

BASE = b"""CRM677_PAGE = 'ok'
PERF_GUIDE839 = "['social','performance'].includes(key);if(key==='pay'&&cat&&last==='performance'){"
def product81(k,cat):
    return 'original'
def basepage89(path,nonce):
    pass
def guide(path):
    js=PERF_GUIDE839.replace('@@PUBLIC@@','')
EXAMPLE = '''{CRM677_CSS if product=="crm" and ENV56=="dev" and not PROD56 else ""}
{CRM677_JS if product=="crm" and ENV56=="dev" and not PROD56 else ""}
{'Planeje sua campanha.' if is_perf839 else 'legacy'}
{a81('/contato/','Falar com a Imagine') if is_perf839 else 'legacy'}'''
"""


class Product(unittest.TestCase):
    def test_guard(self):
        candidate = integrate(BASE)
        with self.assertRaises(ValueError):
            integrate(candidate)
        with self.assertRaises(ValueError):
            integrate(BASE.replace(b'CRM677_PAGE', b'unknown'))
        with self.assertRaises(ValueError):
            integrate(BASE + b'\ndef product81(k,cat): pass\n')
        g = dict(ENV56='dev',PROD56=False,path81=lambda k: '/'+k+'/')
        exec(candidate,g)
        self.assertIn('href="/agents/"',g['product81']('whatsapp',{}))
        self.assertEqual(g['product81']('crm',{}),'original')
        for env,prod in [('prod',True),('dev',True),('test',False)]:
            g.update(ENV56=env,PROD56=prod)
            self.assertEqual(g['product81']('whatsapp',{}),'original')

    def test_page(self):
        body, css, js=components()
        self.assertEqual(re.findall('<section id="([^"]+)"',body),[k for k,_ in SECTIONS])
        ids=re.findall(r'\bid="([^"]+)"',body)
        self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(body.count('R$ 790'),1)
        self.assertEqual(body.count('data-w-plan='),3)
        self.assertEqual(body.count('data-w-info='),27)
        self.assertNotRegex(body,r'<form|onclick=|<script|<iframe|role="tab"|R\$ 199')
        self.assertNotRegex(js,r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|localStorage|window.open|\.submit\(')
        self.assertIn('#F9941D',css)
        self.assertNotIn('@import',css)

    def test_plans(self):
        data=json.loads((HERE/'catalog.json').read_text())
        keys='fee users teams people contacts flows answers runs campaigns'.split()
        self.assertEqual([[p[k] for k in keys] for p in data['plans']],
           [[49900,3,2,500,5000,3,100,1000,1],[99900,8,5,2000,20000,15,500,5000,3],
            [149000,20,10,7500,100000,50,2000,20000,10]])
        self.assertEqual(data['implementation'],79000)


def render_test(src):
    # O HTML fornecido é só a resposta pública do Comercial, sem login.
    if 'data-whatsapp="whatsapp-837-v019"' in src:
        return src
    assert 'data-key="whatsapp"' in src and 'id="mainnav"' in src
    page,css,js=components()
    page=page.replace('@@CRM@@','/servicos/imagine-crm/').replace('@@AGENTS@@','/servicos/agentes-de-ia/')
    src,n=re.subn(r'(<main\b[^>]*>).*?</main>',lambda m:m[1]+page+'</main>',src,count=1,flags=re.S)
    assert n==1
    return src.replace('</style>',css+'</style>',1).replace('</script>',js+'</script>',1)


if __name__=='__main__':
    if '--render' in sys.argv:
        print(render_test(sys.stdin.read()))
    else:
        unittest.main()
