"""Ponto de montagem do painel do cliente. Não cria rota nem serviço HTTP."""
import ast
from pathlib import Path

HERE=Path(__file__).resolve().parent

def integrar(raw):
    src=raw.decode()
    nodes=ast.parse(src).body
    required=set('area24 openPanel24 box24 all24 save24 SeoClienteDev seo3url pdf82'.split())
    if required-{getattr(n,'name',None) for n in nodes} or 'class SitesClienteDev' in src:
        raise ValueError('Dependências da Conta Dev divergentes')
    entry,=[n for n in nodes if isinstance(n,ast.FunctionDef) and n.name=='area24']
    if [a.arg for a in entry.args.args]!='service app path read origin cookies body query'.split():
        raise ValueError('Conferir a rota autenticada')
    block=['SITES4_STYLE='+repr((HERE/'painel.css').read_text()),'SITES4_UI='+repr((HERE/'painel.js').read_text())]
    block.extend((HERE/name).read_text() for name in ('privacidade.py','projeto.py','painel.py'))
    lines=src.splitlines(keepends=True)
    lines.insert(entry.body[0].lineno-1,
        "    if app=='sites' and ENV56=='dev' and not PROD56:\n"
        "        return SitesClienteDev(service,path,read,origin,cookies,body,query).response()\n")
    lines.insert(entry.lineno-1,'\n'.join(block)+'\n')
    result=''.join(lines)
    compile(result,'conta-sites-dev','exec')
    return result.encode()
