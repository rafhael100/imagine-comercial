"""Testes locais dos pontos de composição. Instalação não faz parte desta suíte."""
import re
from unittest import TestCase
from integrate import components,extend,integrate,once,public
from view import SECTIONS


class Product(TestCase):
    def test_structure(self):
        data,page,css,js=components()
        self.assertEqual(re.findall(r'<section [^>]*?id="([^"]+)"',page),['inicio']+[s[0] for s in SECTIONS])
        self.assertEqual(page.count('data-se-plan='),3)
        self.assertEqual(page.count('data-se-extra='),6)
        self.assertEqual(page.count('<details'),17)
        self.assertEqual(page.count('<th scope="row"'),15)
        self.assertEqual(page.count('<h1>'),1)
        self.assertIn('#F9941D',css)
        self.assertNotRegex(page,r'<(?:html|form|script|style|iframe)\b|role="tab"')
        self.assertNotIn('/*SEO_DATA*/',js)
        self.assertNotRegex(js,r'\b(?:fetch|sendBeacon|XMLHttpRequest|WebSocket|localStorage|sessionStorage|postMessage|document\.cookie)\b')
        self.assertNotRegex(page+js,r'R\$\s*240\b|orcamentos_internos|custo_interno')
        self.assertIn('sem acessar o site',page)
        self.assertIn('não escrevemos no CMS',page)
        self.assertIn('não inclui alterações em nenhum site',page)

    def test_prices(self):
        data,*_=components()
        cat=public(data)
        self.assertEqual([c[1] for c in cat['choices'].values()],[39900,89900,159000])
        self.assertIn('R$ 490',cat['terms'])
        self.assertIn('R$ 1.590',cat['help']['autoridade'][0])
        self.assertEqual(set(cat['help']),{'essencial','growth','autoridade','auditoria'})
        self.assertNotIn('240',str(cat))

    def test_guide(self):
        guide=extend("function close(){}\n go(k)\n story.replaceChildren();")
        self.assertIn('seo:guide',guide)
        self.assertIn("seo:choice",guide)
        self.assertNotIn('createElement',guide)
        self.assertNotIn('fetch(',guide)

    def test_incompatible(self):
        for raw in [b'',b'WA837_PAGE = 1',b'SEO_V1 = 0\nWA837_PAGE = 1']:
            with self.assertRaises(ValueError):integrate(raw)
        with self.assertRaises(ValueError):once('aa','a','new')
        with self.assertRaises(ValueError):extend('function close(){}')
