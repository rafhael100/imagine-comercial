"""Integra o painel ao ponto autenticado já existente. Sem novo servidor."""
import ast
from pathlib import Path

HERE = Path(__file__).resolve().parent


def integrar(raw):
    src = raw.decode()
    tree = ast.parse(src)
    funcs = {n.name for n in ast.walk(tree) if isinstance(n,ast.FunctionDef)}
    required = set('area24 workspace24 openPanel24 change24 all24 save24 checks24 box24 pdf82 seoEstimateDev'.split())
    if required - funcs or 'class SeoClienteDev' in src or 'SEO_PUBLIC_2612=' not in src:
        raise ValueError('Rever dependências da Conta Dev')
    entry, = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='area24']
    if [a.arg for a in entry.args.args]!= 'service app path read origin cookies body query'.split():
        raise ValueError('A assinatura da área de clientes mudou')
    # As verificações de acesso do despachante da Conta continuam antes de area24.
    lines = src.splitlines(keepends=True)
    ref, = [n for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='SEO_JS_V1']
    js=ast.literal_eval(ref.value)
    first=js.index('const seoEngineDev=')
    block=js[first:js.index('const registered=new Set(', first)]
    if 'const scanText=' not in block or '</script' in block.lower():
        raise ValueError('Rever verificador de HTML')
    pieces = ['SEO3_STYLE='+repr((HERE/'painel.css').read_text()),'SEO3_UI='+repr((HERE/'painel.js').read_text().replace('/* SEO3_ENGINE */',block))]
    pieces += [(HERE/name).read_text() for name in ('projeto.py','painel.py')]
    lines.insert(entry.body[0].lineno-1,
        "    if app=='seo' and ENV56=='dev' and not PROD56:\n"+
        "        return SeoClienteDev(service,path,read,origin,cookies,body,query).response()\n")
    lines.insert(entry.lineno-1, '\n'.join(pieces)+'\n')
    result = ''.join(lines)
    compile(result,'conta-seo-dev','exec')
    return result.encode()
