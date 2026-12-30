"""Política de cada projeto e conferência da versão. Não publica nem autoriza uma entrega."""
import base64 as _site64
import hashlib as _sitehash
import html as _sitehtml
import json as _sitejson
import re as _sitere

class SitesPrivacy:
    labels = {
        'priv_owner': ('Responsável pelo tratamento dos dados', 150),
        'priv_email': ('E-mail público para solicitações de privacidade', 254),
        'priv_use': ('Dados previstos e finalidade de cada uso', 650),
        'priv_keep': ('Prazo ou critério de conservação', 300),
        'priv_share': ('Com quem os dados são compartilhados', 400),
    }
    modes = {'essenciais':'Somente o necessário', 'leitura':'Lembrar ajustes de leitura neste navegador',
             'outros':'Outras integrações a conferir'}
    missing = 'Complete os dados de privacidade no briefing. Integrações sem verificação impedem a revisão.'
    @classmethod
    def read(cls,b,prior):
        if not any(k.startswith('priv_') for k in b):
            return prior
        p={k:b.get(k,'').strip() for k in cls.labels}
        p['priv_mode']=b.get('priv_mode','essenciais')
        if p['priv_mode'] not in cls.modes or any(len(p[k])>n for k,(_,n) in cls.labels.items()):
            raise ValueError('Confira os campos de privacidade.')
        return p

    @classmethod
    def valid(cls,c):
        p=c.get('privacy')
        if not isinstance(p,dict) or p.get('priv_mode') not in ('essenciais','leitura'):
            return False
        for k,(_,limit) in cls.labels.items():
            v=p.get(k)
            if not isinstance(v,str) or not 2<=len(v.strip())<=limit or _sitere.search(r'[\x00-\x1f\x7f<>]',v):
                return False
        email=p['priv_email']
        return '..' not in email and bool(_sitere.fullmatch(
            r'[A-Za-z0-9_+%-]+(?:\.[A-Za-z0-9_+%-]+)*@(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}',email))

    @classmethod
    def footer(cls,c,live=False):
        p=c.get('privacy') or {}
        e=_sitehtml.escape
        ok=cls.valid(c)
        policy=('<p>Responsável pelo tratamento dos dados — <b>'+e(p['priv_owner'])+'</b>.</p>'
                '<p>Para pedir acesso, correção ou exclusão de dados e exercer outros direitos, escreva para '
                +e(p['priv_email'])+'.</p>'+''.join('<p><b>'+cls.labels[k][0]+'</b> — '+e(p[k])+'</p>'
                for k in ('priv_use','priv_keep','priv_share'))) if ok else '<p>'+cls.missing+'</p>'
        pref='Esta página de leitura não grava cookies, não envia formulários e não usa rastreadores.'
        if ok and p['priv_mode']=='leitura':
            pref+=(' Na demonstração interativa, você pode deixar o navegador lembrar o tamanho do texto e o contraste. '
                   'A escolha fica no dispositivo por até 90 dias. Você pode mudar de ideia a qualquer momento.')
        if live:
            pref+=' <button type="button" id="change">Alterar preferências</button>'
        return ('<footer class="privacy-site" style="overflow-wrap:anywhere"><details><summary>Política de Privacidade</summary>'
                +policy+'<p>Os campos ilustrativos não enviam dados nem inscrevem você em campanhas.</p></details>'
                '<details><summary>Preferências de cookies</summary><p>'+pref+'</p></details></footer>')

    @staticmethod
    def digest(obj):
        raw=_sitejson.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'))
        return _sitehash.sha256(raw.encode()).hexdigest()

    @classmethod
    def check(cls,scope,pid,c,rev):
        if not cls.valid(c) or not pid or not c.get('pages') or not rev:
            return None
        hashes=[]
        for page in c['pages']:
            body=SitesClienteDev.sample_for(c,page,True)
            if not body.endswith(cls.footer(c)) or body.count('<footer')!=1:
                return None
            if _sitere.search(r'<(?:script|iframe|form|img|object|link|embed)\b',body,_sitere.I):
                return None
            html=cls.document(scope,pid,c,page)
            if c['privacy']['priv_mode']=='leitura' and not all(html.count(x)==1 for x in
                    ('id="accept"','id="refuse"','id="configure"','id="change"',cls.script)):
                return None
            hashes.append(cls.digest([body,html]))
        return cls.digest([scope,pid,rev,c,hashes])

    @classmethod
    def current(cls,scope,pid,d):
        return bool(d.get('privacy_review') and d['privacy_review']==cls.check(scope,pid,d.get('c') or {},d.get('rev')))

    @classmethod
    def document(cls,scope,pid,c,page):
        optional=cls.valid(c) and c['privacy']['priv_mode']=='leitura'
        key=cls.digest([scope,pid,c.get('domain'),c.get('privacy'),cls.script,cls.footer(c)])
        sha=_site64.b64encode(_sitehash.sha256(cls.script.encode()).digest()).decode()
        policy="default-src 'none'; base-uri 'none'; form-action 'none'; style-src 'unsafe-inline'"
        if optional:policy+="; script-src 'sha256-"+sha+"'"
        body=SitesClienteDev.sample_for(c,page,True,optional)
        return ('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '<meta http-equiv="Content-Security-Policy" content="'+policy+'"><title>'+_sitehtml.escape(page['title'])+'</title>'
                '<style>body{margin:1rem auto;padding:0 1rem;max-width:48rem;font:1rem/1.55 system-ui;color:#242424;'
                'overflow-wrap:anywhere}button,summary,label{cursor:pointer;min-height:44px;font:inherit}'
                'button{border:1px solid;border-radius:.6rem;color:inherit;background:inherit;padding:.5rem .85rem;margin:.2rem}'
                'aside,footer{border-top:1px solid;padding:1em 0;margin-top:1em}label{display:block}'
                '.large{font-size:125%}.contrast{background:#111;color:white}button:focus-visible,summary:focus-visible{outline:3px solid #ed8c22}'
                '</style><body data-project="'+key+'"><p>Demonstração de leitura · sem envio de dados</p>'
                + (cls.controls if optional else '')+'<main>'+body+'</main>'
                + ('<script>'+cls.script+'</script>' if optional else '')+'</body></html>')

    controls="""<aside aria-labelledby="privacy-title" id="choices" hidden>
<h2 id="privacy-title" tabindex="-1">Suas escolhas de privacidade</h2>
<p>A leitura funciona sem salvar ajustes. Podemos lembrar suas preferências neste navegador por até 90 dias?
Você pode rever sua decisão em Preferências de cookies.</p>
<button id="accept">Aceitar todos</button><button id="refuse">Recusar opcionais</button>
<button id="configure" aria-expanded="false" aria-controls="options">Configurar cookies</button>
<button id="close">Fechar sem alterar</button>
<div id="options" hidden>
<label><input id="text" type="checkbox"> Lembrar tamanho do texto</label>
<label><input id="color" type="checkbox"> Lembrar contraste</label>
<button id="save">Salvar escolhas</button></div></aside>
<div><button id="larger" aria-pressed="false">Texto maior</button>
<button id="contrast" aria-pressed="false">Alto contraste</button></div>
<p role="status" id="result"></p>"""
    script="""(()=>{
'use strict';
const el=id=>document.getElementById(id), key='leitura:'+document.body.dataset.project, ttl=90*86400000;
const modes=[['text','larger','large'],['color','contrast','contrast']];
let choice=null;
function storageError(){el('result').textContent='Não foi possível salvar neste navegador. Os ajustes funcionam somente nesta página.'}
function valid(x){
 return x && Number.isInteger(x.until) && x.until>Date.now() && x.until<=Date.now()+ttl &&
   modes.every(([k])=>typeof x[k]==='boolean' && typeof x[k+'Value']==='boolean' && (x[k]||!x[k+'Value']));
}
function display(id,css,on){document.body.classList.toggle(css,on);el(id).setAttribute('aria-pressed',String(on))}
function read(){
 choice=null;
 try{
   const x=JSON.parse(localStorage.getItem(key));
   if(valid(x))choice=x;
   else if(x!==null)localStorage.removeItem(key);
 }catch{storageError()}
 for(const [k,id,css] of modes)display(id,css,!!choice?.[k+'Value']);
 el('choices').hidden=!!choice;
}
function config(open){
 el('options').hidden=!open;el('configure').setAttribute('aria-expanded',String(open));
 for(const [k] of modes)el(k).checked=!!choice?.[k];
}
function store(){
 try{localStorage.setItem(key,JSON.stringify(choice))}
 catch{choice=null;storageError()}
}
function decide(all){
 const next={until:Date.now()+ttl};
 for(const [k,id,css] of modes){
   next[k]=all??el(k).checked;
   next[k+'Value']=next[k]&&document.body.classList.contains(css);
 }
 choice=next;el('result').textContent='Escolhas salvas. Você pode alterá-las no rodapé.';
 store();el('choices').hidden=true;config(false);el('larger').focus();
}
for(const [k,id,css] of modes)el(id).onclick=()=>{
 const on=!document.body.classList.contains(css); display(id,css,on);
 if(valid(choice)&&choice[k]){choice[k+'Value']=on;store()}
};
el('accept').onclick=()=>decide(true); el('refuse').onclick=()=>decide(false);
el('configure').onclick=()=>config(el('options').hidden);
el('close').onclick=()=>{el('choices').hidden=true;config(false);el('larger').focus()};
el('save').onclick=()=>decide(null);
el('change').onclick=()=>{el('choices').hidden=false;config(true);el('privacy-title').focus()};
addEventListener('storage',e=>{if(e.key===key||e.key===null){read();config(false)}});
read();
})();"""
