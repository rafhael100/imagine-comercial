"""Testes offline. Pacotes sintéticos de QA R80–R106 e módulo comercial Social #838."""
from pathlib import Path
import os
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
from integrate import integrate
from release import transition

PRODUCT = '/servicos/anuncios-patrocinados/'
CALC = '/calculadora-de-anuncios/'
BASE = 'https://comercial.example.test'
CSP = "default-src 'none'; base-uri 'none'; img-src 'self' data:; style-src 'nonce-dev839'; script-src 'nonce-dev839'; connect-src 'self'"


def build(snapshot, g):
    exec(snapshot, g)
    cat = g['catalog80']()
    portal = g['PAGE80']
    off = g['OFFERS81']
    before = g['site81'](PRODUCT, 'dev839')
    assert 'R$ 170' in before and 'id="choose"' in before
    import release
    original_read = release.read_route
    release.read_route = lambda path: g['site81'](path, 'dev839').encode()
    release.check_http(False)
    candidate = integrate(snapshot)
    try:
        integrate(candidate)
    except ValueError:
        pass
    else:
        raise AssertionError('Segunda instalação')
    exec(candidate, g)
    release.check_http(True)
    release.read_route = original_read
    assert cat == g['catalog80']() and portal == g['PAGE80'] and off == g['OFFERS81']
    assert len(cat) == 9
    for path in ['/', '/servicos/', '/comparar-solucoes/', '/faisca/', PRODUCT, CALC]:
        result = g['site81'](path, 'dev839')
        assert 'R$ 170' not in result and 'Math.max(17000,' not in result
        assert '190,00' in result and '890,00' in result, path
    for key in off:
        h = g['site81'](g['path81'](key),'dev839')
        assert ('id="choose"' in h) == (key not in ('performance','social'))
        assert 'id="launch84"' in h and 'id="mainnav"' in h
        if key == 'social':
            assert 'data-social=' in h
    for flag, setting in [('PROD56',True),('ENV56','test')]:
        saved = g[flag]
        g[flag] = setting
        assert 'data-performance=' not in g['site81'](PRODUCT,'dev839')
        g[flag] = saved
    prices = g['PERF839']
    assert prices['activation'] == 49000 and prices['percent'] == 20
    assert [(p['name'], p['floor'], p['limits']) for p in prices['plans']] == [
        ('Básico',19000,[2,6,18,2,2]), ('Ampliado',38000,[4,12,36,4,4]), ('Avançado',57000,[6,18,54,6,6])]
    assert prices['proposals']['art']['options']==[[4,34000],[6,49000],[8,64000]]
    assert prices['proposals']['video']['options']==[[2,48000],[4,92000],[6,132000]]
    print('OK catálogo, checkout legado, 9 serviços, restrição Dev e reaplicação recusada')


def browse(browser,g,width,route=PRODUCT,out=None):
    page = browser.new_page(viewport={'width':width,'height':900}, reduced_motion='reduce', locale='pt-BR')
    errors, requests = [], []
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    page.set_default_timeout(2800)
    html = g['site81'](route,'dev839')
    def intercept(r):
        if r.request.url == BASE+route and r.request.method == 'GET' and r.request.is_navigation_request():
            r.fulfill(body=html,content_type='text/html; charset=utf-8',headers={'Content-Security-Policy':CSP})
        else:
            requests.append(r.request.url)
            r.abort()
    page.route('**/*',intercept)
    if width == 375 and route == PRODUCT:
        page.add_init_script("""sessionStorage.setItem('imagine.checkout.v80', JSON.stringify({cart:{performance:{meta_ads:70000},crm:'basic'},day:10}))""")
    page.goto(BASE+route)
    loc = page.locator
    def check_size():
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
    def values(*expected):
        actual = []
        for name in ('fee','media','activation','total'):
            value = loc('#pf-'+name).inner_text()
            actual.append(None if value=='—' else int(''.join(filter(str.isdigit,value))))
        assert tuple(actual)==expected,(width,route,actual,expected)
    def finish():
        assert not requests and not errors,(requests,errors)
        if width == 375 and route == PRODUCT:
            assert loc('#count').inner_text() == '2'
            assert page.evaluate("JSON.parse(sessionStorage.getItem('imagine.checkout.v80'))")=={'cart':{'performance':{'meta_ads':70000},'crm':'basic'},'day':10}
        else:
            assert page.evaluate('sessionStorage.length+localStorage.length')==0
        check_size()
        page.close()
    assert loc('h1').count()==1 and not loc('#choose,#buy,.pf839 form').count()
    assert page.evaluate('''() => {let ids=[...document.querySelectorAll('[id]')].map(el=>el.id);return ids.length===new Set(ids).size}''')
    for h in loc('a[href]').evaluate_all('els=>els.map(x=>x.getAttribute("href"))'):
        if h.startswith('#'):
            assert h!='#' and loc(h).count()==1,h
        elif h.startswith('/') and not h.startswith(('/en/','/es/','/contratar/')):
            assert g['site81'](urlsplit(h).path,'dev839'),h
        else:
            assert h.startswith(('https://portal.example.test/contratar/', '/contratar/', '/en/', '/es/')),h
    check_size()
    if route.endswith('gestao-google-ads/'):
        values(30000,150000,49000,229000)
    elif route.endswith('gestao-meta-ads/'):
        values(20000,100000,49000,169000)
    else:
        values(50000,250000,98000,398000)
    if route == CALC:
        loc('#pf-video').select_option('48000')
        loc('#meta-plan').select_option('1')
        values(68000,250000,98000,416000)
        loc('#pf-reset').click()
        values(50000,250000,98000,398000)
    if route!=PRODUCT:
        print('OK calculadora ou alias',route)
        return finish()
    assert loc('.pf-info').count()==8 and loc('.pf-tier').count()==3
    assert loc('.pf-choice input[type=checkbox]').count()==2
    assert loc('#plataformas .pf-wait').count()==2
    assert loc('#duvidas summary').count()==9
    for i, p in enumerate(g['PERF839']['plans']):
        el = loc('.pf-tier').nth(i)
        assert el.locator('h3').inner_text()==p['name']
        assert [int(v) for v in el.locator('li b').all_text_contents()]==p['limits']
    if out and width in (1440,768,390):
        for key in ('inicio','planos','simulador','comparacao','oportunidades'):
            if key!='inicio':
                loc('#'+key).evaluate("el=>el.scrollIntoView({behavior:'instant'})")
            page.screenshot(path=str(out/f'Imagine-Performance-{width}-{key}.png'))
        page.evaluate("scrollTo({top:0,behavior:'instant'})")
    if width not in (1440,390,768):
        loc('#meta-plan').select_option('1')
        values(68000,250000,98000,416000)
        print('OK layout e seletor',width)
        return finish()
    if width==390:
        loc('.menu').click()
        assert loc('#mainnav').is_visible()
        page.keyboard.press('Escape')
        assert not loc('#mainnav').is_visible()
    loc('#launch84').click()
    guide = loc('#chatStory')
    assert all(t in guide.inner_text() for t in ('Básico','Ampliado','Avançado','190,00'))
    guide.get_by_text('Como funciona o primeiro pagamento?').click()
    assert 'comprovado' in guide.inner_text()
    page.keyboard.press('Escape')
    for a in loc('.pf-nav a').all():
        if width==390:
            loc('.pf-toggle').click()
        a.click()
        assert page.url.endswith(a.get_attribute('href'))
    for bt in loc('.pf-info').all():
        bt.press('Enter')
        assert loc('.pf839 dialog').is_visible() and len(loc('#pf-detail').inner_text())>40
        check_size()
        page.keyboard.press('Escape')
        assert bt.evaluate('el=>el===document.activeElement')
    for question in loc('#duvidas summary').all():
        question.press('Enter')
        assert question.evaluate('el=>el.parentElement.open')
    for index, card in enumerate(loc('.pf-case').all()):
        for k in ('ask','later','no','yes'):
            button=card.locator(f'[data-decide="{k}"]')
            button.press('Enter')
            assert button.get_attribute('aria-pressed')=='true'
            assert card.locator('.pf-explain').is_visible()==(k=='ask')
            assert card.locator('[aria-pressed=true]').count()==1
        assert 'simulada' in card.locator('.pf-result').inner_text().lower()
        if index==0:
            assert loc('.pf-case').nth(1).locator('[aria-pressed=true]').count()==0
    m, gads = loc('#meta-budget'), loc('#google-budget')
    mp, gp = loc('#meta-plan'), loc('#google-plan')
    m.fill('500')
    gads.fill('3.000')
    values(79000,350000,98000,527000)
    mp.select_option('1')
    assert gp.input_value()=='0'
    values(98000,350000,98000,546000)
    gp.select_option('2')
    m.fill('0')
    gads.fill('0')
    values(95000,0,98000,193000)
    loc('#google-on').uncheck()
    values(38000,0,49000,87000)
    assert gp.is_disabled()
    loc('#meta-on').uncheck()
    values(None,None,None,None)
    loc('#google-on').check()
    values(57000,0,49000,106000)
    loc('#meta-on').check()
    assert mp.input_value()=='1' and gp.input_value()=='2'
    loc('#pf-reset').click()
    loc('[data-plan="2"]').click()
    loc('[data-apply=google]').click()
    assert mp.input_value()=='0' and gp.input_value()=='2'
    gp.select_option('0')
    for val in ('','-1','0,333','1e4','abc','9'*15):
        m.fill(val)
        values(None,None,98000,None)
        assert m.get_attribute('aria-invalid')=='true'
    m.fill('R$ 1.000,05')
    values(50001,250005,98000,398006)
    m.fill('950')
    values(49000,245000,98000,392000)
    loc('#pf-reset').click()
    loc('[data-pf-channel=meta] summary').click()
    for i, limits in enumerate(((3,5,7),(8,13,19),(19,37,55),(3,5,7),(3,5,7))):
        inp=loc('[data-pf-channel=meta] [data-need]').nth(i)
        for n, expected in zip(limits,('Ampliado','Avançado','personalizada')):
            inp.fill(str(n))
            assert expected in loc('[data-pf-channel=meta] .pf-suggest').inner_text()
            assert mp.input_value()=='0' and gp.input_value()=='0'
        inp.fill('-1')
        assert inp.get_attribute('aria-invalid')=='true'
        inp.fill('1')
    loc('#pf-art').select_option('64000')
    loc('#pf-video').select_option('132000')
    assert '1.960,00' in loc('#pf-extra').inner_text()
    values(50000,250000,98000,398000)
    loc('#pf-reset').click()
    assert 'Sem produção' in loc('#pf-extra').inner_text()
    print('OK âncoras, teclado, ajudas, FAQ, Faísca, decisões, valores, 5 limites, adicionais, CSP',width)
    finish()


def recovery():
    for fail in (False,True):
        active,states=[b'old'],[]
        def check(enabled):
            states.append(enabled)
            if fail and enabled:
                raise RuntimeError('falha HTTPS simulada')
        try:
            transition(b'old',b'new',True,lambda:active[0],lambda v: active.__setitem__(0,v),
                       lambda:None,lambda:None,check)
        except RuntimeError as e:
            assert fail and str(e)=='falha HTTPS simulada'
        assert active==([b'old'] if fail else [b'new'])
        assert states==([True,False] if fail else [True])
    print('OK instalação e reversão simuladas')


def suite(snapshot, g, out=None):
    build(snapshot,g)
    recovery()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox','--disable-gpu'])
        for width in (1440,1365,1024,901,768,390,375,320):
            browse(b,g,width,out=out)
        for route in (CALC,'/servicos/gestao-google-ads/','/servicos/gestao-meta-ads/','/servicos/gestao-chatgpt-ads/','/servicos/performance/'):
            browse(b,g,390,route=route)
        b.close()


if __name__ == '__main__':
    # A cópia do renderizador, logotipos e bibliotecas do Dev ficam fora do Git.
    import runpy
    packages, social = (Path(arg).resolve() for arg in sys.argv[1:3])
    sys.path[:0] = [str(packages/'r106'),str(packages/'r105')]
    from pack106 import parts106
    from build106 import patch106
    from qa105 import g, api105, parts104, parts105
    from build105 import php105
    raw, _ = patch106(api105, php105(parts104['adapter.php'].encode(), parts105), parts106(), True)
    with_social = runpy.run_path(str(social/'integrate.py'))['integrate'](raw)
    evidence = os.environ.get('QA_DIR')
    suite(with_social, g, Path(evidence) if evidence else None)
