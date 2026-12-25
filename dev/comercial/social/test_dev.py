"""python test_dev.py /caminho/dos/pacotes — homologação offline do Comercial Dev."""
from pathlib import Path
import json
import os
import shutil
import sys
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from integrate import CATALOG, integrate, project

BASE = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(BASE / 'r106'), str(BASE / 'r105')]
from pack106 import parts106
from build106 import patch106
from qa105 import g, api105, parts104, parts105
from build105 import php105


def mount():
    raw, _ = patch106(api105, php105(parts104['adapter.php'].encode(), parts105), parts106(), True)
    exec(raw, g)
    cat, old, checkout = g['catalog80'](), g['site81'](ROUTE, 'original'), g['PAGE80']
    offers = g['OFFERS81']
    assert len(offers) == 9 and 'id="choose"' in old
    candidate = integrate(raw)
    try:
        integrate(candidate)
    except ValueError:
        pass
    else:
        raise AssertionError("Integração repetida")
    exec(candidate, g)
    assert g['catalog80']() == cat and g['PAGE80'] == checkout
    for k in offers:
        html = g['site81'](g['path81'](k), 'dev838')
        assert ('id="choose"' in html) == (k != 'social'), k
        assert ('id="simulador"' in html) == (k == 'social'), k
        assert 'id="launch84"' in html and 'id="mainnav"' in html
    for path in ['/', '/servicos/', '/comparar-solucoes/', '/faisca/', '/servicos/redes-sociais/']:
        html = g['site81'](path, 'dev838')
        assert 'R$ 890,00' in html and 'R$ 490,00 por marca' in html and 'Premium' not in html
    for key, value in [('PROD56', True), ('ENV56','other')]:
        save = g[key]
        g[key] = value
        assert 'data-social=' not in g['site81'](ROUTE,'test')
        g[key] = save
    doc = json.loads(CATALOG.read_text())
    plans = project(doc)['plans']
    assert [(p['name'], p['fee'], p['original'], p['static_posts'], p['carousels'], p['reels'],
             p['stories'], p['rounds']) for p in plans] == [
        ('Presença',89000,8,6,2,0,4,1), ('Crescimento',149000,12,6,4,2,8,1),
        ('Autoridade',229000,16,8,4,4,12,2)]
    doc['plans'][1]['monthly_price_cents'] += 1
    try:
        project(doc)
    except ValueError:
        pass
    else:
        raise AssertionError("Catálogo divergente")
    print('OK catálogo, 9 serviços, alias, comparação, Faísca, checkout, produção inalterada e reaplicação recusada')
    return g['site81'](ROUTE, 'dev838')


def verify(browser, html, w):
    page = browser.new_page(viewport={'width':w,'height':844}, reduced_motion="reduce", service_workers="block")
    errors, requests = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type=='error' else None)
    page.set_default_timeout(3200)
    def intercept(r):
        if r.request.url == URL and r.request.method=='GET' and r.request.is_navigation_request():
            r.fulfill(body=html, content_type='text/html; charset=utf-8', headers={'Content-Security-Policy':
                "default-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'; img-src 'self' data:; style-src 'nonce-dev838'; script-src 'nonce-dev838'; connect-src 'self'"})
        else:
            requests.append(r.request.url)
            r.abort()
    page.route('**/*',intercept)
    page.goto(URL)
    loc = page.locator
    def fits():
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), w
    def number(key):
        return int(''.join(filter(str.isdigit,loc('#is-'+key).inner_text())))
    def totals(first, extra, fee):
        assert [number(k) for k in ('total','extras','fee','recurring')] == [first,extra,fee,fee]
    assert loc('h1').count()==1 and loc('.is-featured h3').inner_text()=='Crescimento'
    assert loc('[data-help]').count()==18 and loc('[data-extra]').count()==6
    assert page.evaluate('''() => {const a=[...document.querySelectorAll('[id]')].map(e=>e.id);return a.length===new Set(a).size}''')
    for href in loc('a[href]').evaluate_all('els=>els.map(x=>x.getAttribute("href"))'):
        if href.startswith('#'):
            assert len(href)>1 and loc(href).count()==1,href
        elif href.startswith('/') and not href.startswith(('/en/','/es/','/contratar/')):
            assert g['site81'](urlsplit(href).path,'dev838')
        else:
            assert href.startswith(('https://portal.example.test/contratar/', '/contratar/', '/en/', '/es/')),href
    fits()
    totals(198000,0,149000)
    if w not in (390,1440):
        loc('#comparacao summary').click()
        fits()
        print('OK layout',w)
        page.close()
        return
    if w==390:
        loc('.menu').click()
        assert loc('#mainnav').is_visible()
        page.keyboard.press('Escape')
        assert not loc('#mainnav').is_visible()
    loc('#launch84').click()
    guide = loc('#chatStory')
    assert all(x in guide.inner_text() for x in ('Presença','Crescimento','Autoridade','890,00'))
    guide.get_by_text('Como funciona o primeiro pagamento?').click()
    assert 'antecipad' in guide.inner_text() and 'proporcional' not in guide.inner_text()
    page.keyboard.press('Escape')
    for a in loc('.is-nav a').all():
        a.click()
        assert page.url.endswith(a.get_attribute('href'))
    for k,first,fee in [('presenca',138000,89000),('autoridade',278000,229000),('crescimento',198000,149000)]:
        loc('[data-select="'+k+'"]').click()
        totals(first,0,fee)
    loc('#comparacao summary').press('Enter')
    fits()
    for btn in loc('[data-help]').all():
        btn.press('Enter')
        assert loc('#is-info').is_visible() and len(loc('#is-detail').inner_text())>28
        fits()
        page.keyboard.press('Escape')
        assert btn.evaluate('e=>e===document.activeElement')
    loc('[data-kind=fixed]').click()
    assert loc('.is-extra:visible').count()==4
    loc('[data-kind=scope]').click()
    assert loc('.is-extra:visible').count()==2
    loc('[data-kind=all]').click()
    loc('[data-extra=extra_reel]').click()
    totals(223000,25000,149000)
    for key in ['extra_static_post','extra_carousel','extra_derivative_stories']:
        loc('[data-extra="'+key+'"]').click()
    totals(260000,62000,149000)
    for key in ['additional_profile_distribution','public_comment_management']:
        loc('[data-extra="'+key+'"]').click()
        assert loc('#'+key).is_checked()
        totals(260000,62000,149000)
    loc('#extra_reel + button').click()
    totals(285000,87000,149000)
    loc('#is-proposal').click()
    value = loc('#is-text').input_value()
    assert 'Gestão de comentários' in value and 'perfil adicional' in value and '2.850,00' in value
    assert '790,00' not in value and '250,00' not in value
    fits()
    loc('#is-clipboard').click()
    loc('#is-status:not(:empty)').wait_for()
    loc('#is-copy [data-close]').click()
    assert loc('#is-proposal').evaluate('e=>e===document.activeElement')
    for n in ['-1','1.5','','9007199254740991']:
        loc('#extra_reel').fill(n)
        assert loc('#is-proposal').is_disabled() and loc('#is-total').inner_text()=='—'
    loc('#is-reset').click()
    totals(198000,0,149000)
    assert not loc('#is-request').inner_text()
    for b in loc('[data-channel-example]').all():
        b.click()
        assert loc('#is-variant').inner_text()==b.get_attribute('data-title')
    for faq in loc('#perguntas summary').all():
        faq.press('Enter')
        assert faq.evaluate('e=>e.parentElement.open')
    fits()
    assert page.evaluate('sessionStorage.length+localStorage.length')==0
    assert not errors and not requests,(errors,requests)
    print('OK interações, 18 ajudas, teclado, FAQ, links, simulador, propostas, CSP e zero requisições extras',w)
    page.close()


if __name__ == '__main__':
    ROUTE = '/servicos/gestao-de-redes-sociais/'
    URL = 'https://comercial.example.test'+ROUTE
    html = mount()
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or shutil.which('chromium'),
                               args=['--no-sandbox','--disable-gpu'])
        for width in (1440,1100,901,768,390,360,320):
            verify(b,html,width)
        b.close()

    from release import transition
    for fail in (False, True):
        history, active = [], [b'base']
        def check(installed):
            history.append(installed)
            if installed and fail:
                raise RuntimeError('HTTPS simulado')
        try:
            transition(b'base', b'candidate', True, lambda: active[0], lambda v: active.__setitem__(0, v),
                       lambda: None, lambda: None, check)
        except RuntimeError as exc:
            assert fail and str(exc) == 'HTTPS simulado'
        assert history == ([True, False] if fail else [True])
        assert active == ([b'base'] if fail else [b'candidate'])
    print('OK substituição e reversão simuladas')
