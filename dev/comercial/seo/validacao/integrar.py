"""Segunda etapa sobre a vitrine v1 instalada. A composição falha se a base mudar."""
import ast
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PORTAL='https://portal-dev.imaginecomunica.com.br'
ENGINE='eb3c5bf6be4feb95f0e3508eaadd771166ec948a7a4521db48c62277e4144b4e'

def read(n):
    return (ROOT/n).read_text(encoding='utf-8')

def once(s,a,b):
    if s.count(a)!=1:raise ValueError('Confira o encaixe '+a[:42])
    return s.replace(a,b,1)

def icons(s):
    shapes={
      '✓':'M4 12l5 5L20 6','☰':'M3 5h18M3 12h18M3 19h18','↗':'M5 19 19 5M6 5h13v13',
      '⌕':'M16 16l5 5M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0',
      '✎':'M4 16 16 4l4 4L8 20l-5 1zM13 7l4 4','◎':'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
      '✦':'M12 2q1 9 10 10-9 1-10 10Q11 13 2 12 11 11 12 2z','▥':'M3 20h18M6 16V7m6 9V3m6 13v-6',
      '⌂':'M2 11 12 3l10 8m-17-2v12h5v-7h4v7h5V9','◫':'M3 4h18v16H3zM10 4v16',
      '◉':'M2 12q10-16 20 0-10 16-20 0zM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
      '☷':'M3 5h1m4 0h13M3 12h1m4 0h13M3 19h1m4 0h13','◷':'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6v6l4 3','−':'M5 12h14'}
    def insert(m):
        return '<svg class="se-art" aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="'+shapes[m[0]]+'"/></svg>'
    return ''.join(part if i%2 else re.sub('['+''.join(shapes)+']',insert,part)
                   for i,part in enumerate(re.split(r'(<[^>]*>)',s)))

def presentation(s):
    s=once(s,'data-seo="comercial-v1"','data-seo="comercial-v1" data-seo-checks="v2"')
    s=once(s,'Pré-avaliação gratuita em demonstração. Só conferimos o formato do endereço, sem acessar o site.</p>',
        'Pré-avaliação gratuita de sete sinais do HTML. A leitura por URL está disponível em páginas públicas do Comercial Dev. Para outros sites, use um arquivo HTML salvo no seu dispositivo.</p>\n'+read('analise.html'))
    s=once(s,'Confira o formato da URL gratuitamente e escolha o objetivo com o Faísca. O diagnóstico real ainda está em homologação.',
         'Analise o HTML de uma página e converse com o Faísca sobre os próximos passos. A auditoria completa é um serviço separado.')
    s=once(s,'O Portal vai apresentar o Contrato-Mestre e o termo de SEO para aceite único. Esta revisão não altera o carrinho, não ativa serviços e não envia dados ao Portal.</p>',
         'Ao abrir o Portal Dev, você compartilha apenas a modalidade, o plano, o tipo de site e os adicionais indicados. A simulação preserva seu carrinho e não gera contrato, cobrança ou ativação.</p>'
         '<a class="se-btn se-orange" id="se-portal" rel="noopener noreferrer" target="_blank">Conferir valores no Portal Dev (nova aba)</a>')
    return icons(once(s,'class="se-btn se-orange" type="button" id="se-close"','class="se-btn se-outline" type="button" id="se-close"'))

def guide(s):
    s=once(s,"['seo-choice','seo-check']","['seo-choice','seo-check','seo-scan']")
    s=once(s,"if(key==='seo-check'||key==='seo-choice')","if(key==='seo-check'||key==='seo-choice'||key==='seo-scan')")
    s=once(s,'Não visitei o site nem fiz um diagnóstico. ','Não visitei o site nem fiz um diagnóstico. Para conferir sete sinais da página, use Analisar HTML local. ')
    key="    if(key==='seo-scope'){"
    return once(s,key,"""    if(key==='seo-scan'){
      const n=Number(by('seo-v1').dataset.seReview);
      title='Como usar a pré-avaliação';
      answer=(n===0?'Os sete sinais passaram. Isso não garante indexação ou posição. ':
        n===1?'Comece pelo ponto sinalizado para revisão. ':'Comece pelos '+n+' pontos sinalizados para revisão. ')+
        'O resultado se limita ao HTML. Para um diagnóstico com recomendações, escolha a Auditoria Avulsa. Para acompanhar mudanças mês a mês, compare os planos de gestão. Quem mantém um site externo aplica os ajustes.';
    }
"""+key)

def analysis(js,server):
    meta=read('head-metadata-attributes.mjs')
    if hashlib.sha256(meta.encode()).hexdigest()!=ENGINE:raise ValueError('Motor divergente')
    checks,=[ast.literal_eval(n.value) for n in ast.parse(server).body
             if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='SEO_CHECKS_2612']
    block=once(read('analise.js'),'/* ENGINE_STATIC */',re.sub('^export function','function',meta,flags=re.M))
    block=once(block,'/* CHECK_NAMES */null',json.dumps(checks,ensure_ascii=False))
    i=js.index('  function evaluate(){')
    j=js.index("  url.addEventListener('input'",i)
    js=js[:i]+block+'\n'+js[j:]
    k="    set('review-text',lines.join("
    js=once(js,k,"    by('se-portal').href='"+PORTAL+"/contratar/#seo-v1='+encodeURIComponent(JSON.stringify(state));\n"+k)
    if '</script' in js.lower():raise ValueError('HTML não permitido em script')
    return js

def review(page):
    js=read('resumo.js')
    if '</script' in js.lower():raise ValueError('Rever código da simulação')
    page=once(page,'</style>',read('resumo.css')+'</style>')
    page=once(page,'function save(){sessionStorage.setItem(storage,',
        "function save(){if(location.hash.startsWith('#seo-v1='))return;sessionStorage.setItem(storage,")
    page=once(page,' story.replaceChildren();',""" if(!cat && by('seo-review-dev')){
   const area=by('seo-review-dev'),name=area.querySelector('h1')?.textContent;
   const details=area.querySelector('.seo-review-grid .box p');
   title=details?'Como revisar '+name:'Simulação do Imagine SEO';
   answer=(details?details.textContent+' ':'')+
     'O resumo separa a mensalidade dos serviços avulsos. Itens sob orçamento ficam fora do total. Você pode revisar os valores sem conectar o Google. Nenhum pedido foi criado.';
   choices=[['Rever os planos',data.sales+'/servicos/seo/#planos'],['Entender a auditoria',data.sales+'/servicos/seo/#auditoria'],['Voltar ao simulador',data.sales+'/servicos/seo/#simulador']];
 }
 story.replaceChildren();""")
    k='async function route(){' 
    return once(page,k,js+'\n'+k+"\n if(location.hash.startsWith('#seo-v1='))return seoPortalDev();")

def integrar(raw):
    src=raw.decode()
    if 'SEO_PUBLIC_2612=' in src or 'SEO_PAGE_V1 = ' not in src:raise ValueError('Base não é a vitrine v1')
    server=read('portal.py')
    def adapt(key,f):
        nonlocal src
        row,=[x for x in src.splitlines() if x.startswith(key)]
        value=ast.literal_eval(row[len(key):])
        src=once(src,row,key+repr(f(value)))
        return value
    adapt('SEO_PAGE_V1 = ',presentation)
    adapt('SEO_CSS_V1 = ',lambda s:s.replace("content:'−'","content:'-'")+'\n'+read('analise.css'))
    js=adapt('SEO_JS_V1 = ',lambda s:analysis(s,server))
    cat,_=json.JSONDecoder().raw_decode(js.split('const cat=',1)[1])
    if cat['versao_comercial']!='1.0':raise ValueError('Revisar tabela')
    adapt('SEO_GUIDE_V1 = ',guide)
    adapt('PAGE80=',review)
    key='def respond80(h,app,b):'
    src=once(src,key,'SEO_PUBLIC_2612='+repr(cat)+'\n'+server+'\n'+key+"""
    if b.get('op') in ('seoReportDev','seoEstimateDev'):
        return seoReadDev(app,b,digest(h.headers.get('X-Real-IP','')))""")
    compile(src,'comercial-seo-consulta.py','exec')
    return src.encode()
