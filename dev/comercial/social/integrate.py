"""Adaptador da vitrine servida por site81 no Dev. Gera bytes sem instalar."""
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parents[2] / "docs/social/Imagine-Social-Catalogo-v1.0.json"
# Documento aprovado, normalizado sem depender de indentação nem finais de linha.
PIN = "ca49700105a78b37a67849374e80bb266534d8880e4fc690da7a9d472a734090"


def project(doc):
    digest = hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    if digest != PIN:
        raise ValueError("Catálogo alterado. Revisar preços e limites antes de atualizar a versão.")
    plans = []
    for p in doc["plans"]:
        mix = p["included_format_mix"]
        if sum(mix.values()) != p["feed_originals_per_month"]:
            raise ValueError("Composição incompatível com o total do feed")
        if p["monthly_price_cents"] + p["implementation_fee_cents"] != p["initial_total_cents"]:
            raise ValueError("Entrada inconsistente")
        plans.append(dict(id=p["id"], name=p["name"], fee=p["monthly_price_cents"],
                          original=p["feed_originals_per_month"], stories=p["derivative_story_frames_per_month"],
                          rounds=p["revision_rounds_per_piece"], badge=p["commercial_badge"],
                          campaign=p["planning"] == "monthly_with_thematic_campaigns",
                          follow=p["follow_up"], **mix))
    return dict(version=doc["catalog_id"], plans=plans, setup=doc["billing_terms"]["implementation_fee"]["amount_cents"],
                extras=[dict(id=a["id"], name=a["name"], price=a["amount_cents"],
                             floor=a.get("minimum_amount_cents")) for a in doc["addons"]])


def once(src, before, after):
    if src.count(before) != 1:
        raise ValueError(f"Base incompatível ou já atualizada em {before[:45]!r}")
    return src.replace(before, after)


def integrate(raw):
    src = raw.decode("utf-8")
    if "SOCIAL838 =" in src:
        raise ValueError("Vitrine já instalada")
    data = project(json.loads(CATALOG.read_text(encoding="utf-8")))
    def asset(name):
        return (HERE / name).read_text(encoding="utf-8")
    # Projeta os dados apenas nos dois leitores da vitrine. O checkout continua
    # usando catalog80, inclusive para pedidos anteriores e os demais serviços.
    src = once(src, "    cat=catalog80()\n    slug=path.split",
               "    cat=social_catalog838(catalog80())\n    slug=path.split")
    src = once(src, "    c=catalog80()\n    cat={k:dict(name=desc81",
               "    c=social_catalog838(catalog80())\n    cat={k:dict(name=desc81")
    src = once(src, "def extras81(k,cat):", """def extras81(k,cat):
    if k=='social' and cat[k].get('social_version'):
        return 'Implantação única de '+money81(SOCIAL838['setup'])+' por marca. Implantação e primeira mensalidade antecipadas.'""")
    src = once(src, "        after='R$ 79,90 a partir do 90º dia'",
               """        if k=='social' and p.get('social_version'):upfront=money81(SOCIAL838['setup'])+' por marca'
        after='R$ 79,90 a partir do 90º dia'""")
    src = once(src, "def product81(k,cat):", """def product81(k,cat):
    if k=='social' and cat[k].get('social_version'):return social_page838(cat)""")
    src = once(src, "    script=JS81.replace('@@CAT@@',", """    is_social838=product=='social' and cat['social'].get('social_version')
    script=JS81.replace('@@CAT@@',""")
    src = once(src, '<style nonce="{nonce}">{CSS81}</style></head>',
               '<style nonce="{nonce}">{CSS81}{SOCIAL_CSS838 if is_social838 else ""}</style></head>')
    src = once(src, '<script nonce="{nonce}">{script}</script></body></html>',
               '<script nonce="{nonce}">{script}{SOCIAL_JS838 if is_social838 else ""}</script></body></html>')
    # Adaptar só o guia comercial. Não editar o widget privado do Portal.
    line, = (s for s in src.splitlines() if s.startswith("GUIDE89="))
    guide = ast.literal_eval(line.partition("=")[2])
    guide = once(guide, "['Ver detalhes e contratar →',p.url+",
                 "[key==='social'?'Ver planos e simular →':'Ver detalhes e contratar →',p.url+")
    guide = once(guide, "if(key==='pay'){", """if(key==='pay'&&cat&&last==='social'){
 title='O que pago no Imagine Social?';
 answer=cat.social.extra+' Os próximos ciclos também são antecipados. Adicionais dependem do seu aceite.';
 choices=[['Montar uma simulação',cat.social.url+'#simulador'],more];
 }else if(key==='pay'){""")
    guide = once(guide, "if(key==='start'&&here)key=here;",
                 "if(key==='start'&&here)key=here;if(key==='home')last='';")
    src = once(src, "    js=GUIDE89.replace('@@PUBLIC@@',",
               "    js=SOCIAL_GUIDE838.replace('@@PUBLIC@@',")
    injected = "\n".join([
        "SOCIAL838 = " + repr(data),
        "SOCIAL_CSS838 = " + repr(asset("social.css")),
        "SOCIAL_JS838 = " + repr("\n;" + asset("social.js")),
        "SOCIAL_GUIDE838 = " + repr(guide),
        asset("view.py"), "",
    ])
    src = once(src, "def basepage89(path,nonce):", injected + "def basepage89(path,nonce):")
    compile(src, "comercial-dev.py", "exec")
    return src.encode("utf-8")
