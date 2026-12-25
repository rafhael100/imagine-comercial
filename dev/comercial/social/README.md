# Imagine Social no Comercial Dev · #838

[Handoff v1.1](../../../docs/social/Imagine-Social-Vitrine-Comercial-Handoff-Work-v1.1.md) · [Catálogo v1.0](../../../docs/social/Imagine-Social-Catalogo-v1.0.json) · [Rota Dev](https://comercial-dev.imaginecomunica.com.br/servicos/gestao-de-redes-sociais/)

## Diagnóstico de 25/12/2026

| Área | Antes | Entrega e limite |
|---|---|---|
| Comercial | Pronta a estrutura R81, com renderização no serviço Conta, Faísca R89, acesso ao Portal e transições posteriores. A main contém documentação. | Adaptador de código incremental para o renderizador Dev existente. Usa a mesma rota e o alias, cabeçalho, rodapé, menu, componentes de FAQ e chamadas, navegação do Portal e carrinho. |
| Oferta | Divergente. O Dev mostrava Essencial, Profissional e Premium por 490, 790 e 1.290 reais, sem ativação e com primeiro período proporcional. | Catálogo de apresentação separado. Cartões, comparação geral, página, guia público e simulação derivam da definição aprovada. O HTML anexo era uma demonstração do CRM. Para o layout foi utilizada a prévia comercial v0.1 indicada na issue. |
| Contratação | Parcial. O Portal calcula os pedidos com a tabela anterior. | Os valores novos não são enviados ao checkout antigo. O simulador monta um resumo copiável e oferece acesso a Contato. A revisão de pedidos existentes continua disponível. Não há envio automático. |
| Social | Parcial. O fluxo legado revê versões, zera a autorização em edições e registra simulações. O módulo de valor mensal existente permite comprovar entregas por rede. | A vitrine explica o fluxo. No ensaio local do módulo de valor foram verificados o aceite externo, o isolamento por rede, a recusa de versão incorreta, duplicação e URL repetida. Não houve alteração do publicador nem homologação de automação ao vivo. |
| Canais | Instagram e Facebook na definição-base. | LinkedIn empresarial e Perfil da Empresa no Google em planejamento. Dependem de escopo comercial, API, permissões, formatos e homologação. |

## Contrato de apresentação

`integrate.py` valida o documento completo com SHA-256 normalizado e recusa divergência ou uma segunda aplicação. A geração injeta os componentes do produto em `product81` e os recursos da página sob o nonce do Comercial. A projeção é exclusiva do Dev. Nenhuma mudança em `catalog80`, `cart80`, `PLANS74`, SSO, gateway, contratos, administração ou dados de clientes.

| ID v1.0 | Mensal em centavos | Entrada em centavos | Estáticas + carrosséis + Reels | Stories em telas | Rodadas |
|---|---:|---:|---|---:|---:|
| presenca | 89000 | 138000 | 6 + 2 + 0 | 4 | 1 |
| crescimento | 149000 | 198000 | 6 + 4 + 2 | 8 | 1 |
| autoridade | 229000 | 278000 | 8 + 4 + 4 | 12 | 2 |

A implantação de 49000 centavos por marca entra uma vez. Os quatro adicionais fixos usam os IDs e preços originais do JSON. Somente o primeiro total inclui os avulsos simulados. O perfil adicional e a gestão de comentários mantêm preço final nulo e exigem orçamento e aceite à parte. O Portal precisa versionar novas ofertas, condições e direitos antes de abrir a venda. Não mapear planos antigos por posição ou migrar assinaturas automaticamente. A vigência dos contratos existentes permanece intacta.

## Evidência local e reprodução

Ensaio de integração com a cadeia de versões Dev até a R106, com as dependências privadas de homologação da Imagine, dados de teste e chamadas externas bloqueadas. Extraia os pacotes de ensaio do Comercial R81, Contratos R82, Conta R83, Faísca R84–89, Portal R90, Conta R105 e Central de Avisos R106 na mesma pasta de teste. Use Python 3, Playwright, Chromium, PyMuPDF e cryptography.

```sh
node --check dev/comercial/social/social.js
CHROMIUM=/caminho/do/chromium python3 -B dev/comercial/social/test_dev.py /pasta/das/versoes
```

- Verificações aprovadas em Chromium a 1440, 1100, 901, 768, 390, 360 e 320 px sem rolagem horizontal da página.
- Em 1440 e 390 px, navegação, links, teclado, 18 ajudas com retorno de foco, dez perguntas, filtros, quatro exemplos, Faísca, resumo e reinício testados sob CSP, sem erro JS ou requisição extra. Os destinos de login e contato foram conferidos sem autenticação ou envio.
- Entradas de R$ 1.380, R$ 1.980 e R$ 2.780. Crescimento com Reel extra resulta em R$ 2.230 e mantém R$ 1.490 nos próximos ciclos. Uma unidade de cada extra fixo soma R$ 620. Duas propostas marcadas mantêm o mesmo total. Valores negativos, fracionários, vazios e fora da precisão são recusados.
- Também foram verificados os nove serviços, o alias, o catálogo financeiro inalterado, os controles fora do Dev, reaplicação e reversão simulada por falha no HTTPS.

## Instalação manual e reversão

Somente na VPS Dev autorizada. Usar cópia restrita do commit e verificar o hash do manifesto por canal independente antes de conferir `sha256sum -c dev/comercial/social/SHA256SUMS` na raiz. O instalador pressupõe a cadeia da Conta Dev existente e verifica o instalador local R106. Não há workflow de publicação automática.

```sh
python3 -IB dev/comercial/social/release.py plan "$DIRETORIO_DE_OPERACOES_DEV"
python3 -IB dev/comercial/social/release.py apply "$DIRETORIO_DE_OPERACOES_DEV"
python3 -IB dev/comercial/social/release.py verify "$DIRETORIO_DE_OPERACOES_DEV"
```

O plano confere o estado do Dev e o candidato antes da troca. A aplicação mantém cópia exclusiva `social838.before`, bloqueio concorrente, substituição atômica e reinício só da Conta Dev. Falha na saúde ou verificação HTTPS reverte se a versão ainda for a candidata. Para reversão manual, use `back` no lugar de `verify` com o mesmo commit. Alteração posterior divergente interrompe a operação para preservar o trabalho concorrente. A existência do código e o teste local não atestam instalação na VPS.
