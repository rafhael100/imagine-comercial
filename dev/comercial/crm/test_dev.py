"""Teste com HTML sintético e nonce test677 do site81. Não acessa a rede."""
import os, sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright

data=json.loads(Path(__file__).with_name('catalog.json').read_text())
page=Path(sys.argv[1]).read_text()
assert page.count('data-crm="crm-677-v06"')==1 and page.count('id="choose"')==1
assert 'id="launch84"' in page and 'id="mainnav"' in page
assert [(p['price'],p['users'],p['rules'],p['execs'],p['gb']) for p in data['plans']]==[(69,1,3,1000,1),(149,3,5,5000,5),(299,8,20,20000,20),(599,20,50,60000,50)]
csp="default-src 'none'; img-src 'self' data:; style-src 'nonce-test677'; script-src 'nonce-test677'; connect-src 'self'"
url='https://dev.example.test/servicos/imagine-crm/'
def run(width,b):
 p=b.new_page(reduced_motion='reduce',viewport={'width':width,'height':920})
 p.set_default_timeout(2700)
 failures=[]
 p.on('pageerror',lambda x:failures.append(str(x)))
 p.on('console',lambda m:failures.append(m.text) if m.type=='error' else None)
 def offline(r):
  if r.request.url==url and r.request.method=='GET':
   return r.fulfill(content_type='text/html',body=page,headers={'Content-Security-Policy':csp})
  failures.append(r.request.url)
  r.abort()
 p.route('**/*',offline)
 p.goto(url)
 q=p.locator
 def num(id):
  return int(''.join(x for x in q('#'+id).inner_text() if x.isdigit()))
 def cap(section):
  if os.getenv('QA_DIR'):
   p.evaluate("x=>document.getElementById(x).scrollIntoView({behavior:'instant'})",section)
   p.screenshot(path=os.path.join(os.environ['QA_DIR'],f'{width}-{section}.png'),animations='disabled')
 assert not failures,failures
 assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
 assert p.evaluate("Array.from(document.querySelectorAll('#crm677 a[href^=\"#\"]')).every(a=>document.querySelector(a.hash))")
 assert p.evaluate("document.querySelectorAll('[id]').length===new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size")
 assert q('#crm677 form').count()==0
 assert q('#inicio .dash-head small').inner_text()=='Painel ilustrativo · dados fictícios'
 assert q('#inicio .dash-metric small').all_inner_texts()==['Leads ativos','Oportunidades','Conversões']
 assert q('#inicio .dash-metric b').all_inner_texts()==['248','64','21']
 assert q('#inicio .dash-metric').evaluate_all("els=>els.every(el=>el.scrollWidth<=el.clientWidth)")
 assert 'Total inicial estimado' in q('#simulador').inner_text()
 assert q('[data-help]').count()==51 and q('[data-case]').count()==6
 assert q('[data-template-case]').count()==4
 if width in [1440,768,390]:
  for k in ('inicio','auto4-demo','planos','simulador'): cap(k)
  q('#inicio a[href="#automacoes"]').click()
  assert p.url.endswith('#automacoes')
  for grp,n in [('ia',1),('captacao',2),('vendas',1),('relacionamento',2),('all',6)]:
   q(f'[data-journey-filter="{grp}"]').click()
   assert q('[data-case]:visible').count()==n
   assert q('[data-case][aria-pressed=true]:visible').count()==1
  for i,case in enumerate(data['cases']):
   q(f'[data-case="{i}"]').press('Enter')
   assert q('#auto4-case-title').inner_text()==case['title']
   assert case['permission'] in q('#ci-permissions').inner_text()
  for el in q('[data-template-case]').all():
   el.click()
   assert q(f'[data-case="{el.get_attribute("data-template-case")}"]').get_attribute('aria-pressed')=='true'
  q('[data-source=unknown]').click()
  assert q('#leadChannel').inner_text()=='Origem não identificada'
  q('#compareSearch').fill('acionamentos')
  assert 0<q('.compare-feature:visible').count()<51
  q('#collapseGroups').click()
  assert not q('.compare-feature:visible').count()
  q('#expandGroups').click()
  assert q('.compare-feature:visible').count()<51
  q('#compareSearch').fill('')
  assert q('.compare-feature:visible').count()==51
  for el in q('[data-help]').all():
   el.focus();el.press('Enter')
   assert q('#featureClose').evaluate('b=>b===document.activeElement')
   assert q('#featureDescription').inner_text()
   p.keyboard.press('Escape')
   assert el.evaluate('b=>b===document.activeElement')
  for i,v in enumerate([69,149,299,599]):
   q(f'[data-choose="{i}"]').click()
   assert num('sumMonth')==v*100
   assert str([3,5,20,50][i]) in q('#selectedDetails').inner_text()
   assert q('[data-step="rules:1"]').is_disabled()==(i==0)
  q('[data-step="rules:1"]').click();q('[data-step="exec:1"]').click()
  assert (num('sumMonth'),num('sumCycle'),num('sumFirst'))==(64800,4900,69700)
  q('#planSelect').select_option('0')
  assert num('sumMonth')==6900 and num('sumCycle')==4900
  q('#planSelect').select_option('1')
  q('#agendaToggle').check();q('[data-step="prof:1"]').click()
  assert num('sumMonth')==24700
  q('#storageSelect').select_option('1')
  assert num('sumMonth')==25490
  q('#duvidas summary').first.press('Enter')
  assert q('#duvidas details[open]').count()
  assert not p.evaluate('localStorage.length')
  q('.ci-legacy summary').click()
  assert q('#choose').is_visible() and '89,00' in q('#choose').inner_text()
  q('#launch84').click()
  assert q('#chat84').is_visible()
 assert not failures,failures
 print('OK',width,'fluxos completos' if width in [1440,768,390] else 'largura e estrutura')
 p.close()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROMIUM'])
 for size in (1440,1280,1024,901,768,390,375,320):run(size,b)
 b.close()
