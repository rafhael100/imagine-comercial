# Imagine Performance no Comercial Dev · tarefa #839

[Handoff v1.1](../../../docs/performance/Imagine-Performance-Vitrine-Comercial-Handoff-Work-v1.1.md) · [Vitrine](https://comercial-dev.imaginecomunica.com.br/servicos/anuncios-patrocinados/) · [Catálogo aprovado](https://github.com/rafhael100/imagine-performance-ai/blob/main/docs/performance-ai/PERF-COM-2026-12-23-PACOTES-APROVADOS-GUIA-WORK.md) · [Oportunidades](https://github.com/rafhael100/imagine-performance-ai/blob/main/docs/performance-ai/solicitacoes/OPORTUNIDADES.md)

## Auditoria de 26/12/2026

O Comercial Dev entrega HTML pelo renderizador site81 da Conta, com o guia público R89, navegação do Portal e a extensão [Social #838](https://github.com/rafhael100/imagine-comercial/tree/3a49a28e1656953e99969c5dc679b5a1c5cd6125/dev/comercial/social). A orientação Astro na documentação do Comercial descreve a arquitetura pretendida. Aplicar um arquivo HTML independente perderia o menu, o carrinho, o Portal e o Faísca.

Antes da alteração, a rota usava o formulário genérico de pedido com mínimo histórico de R$ 170 e uma opção de ChatGPT Ads. A tabela de pedidos previa mínimos de mídia de R$ 700 e R$ 1.000. A vitrine passa a aceitar cenários menores sem encaminhá-los ao checkout. O Portal mantém os pedidos, contratos e regras de pagamento das versões antigas. A Conta preserva o acesso federado ao painel de campanhas. O repositório Performance documenta jornadas, aprovações e integrações, inclusive CRM opcional. Esses documentos não comprovam conectores ativos.

## Componentes

- catalog.json reúne os valores em centavos. A ordem dos limites é campanhas, grupos, anúncios, ofertas simultâneas e pedidos comerciais no mês.
- integrate.py adapta somente os leitores públicos em Dev. Reutiliza a rota e os aliases, a calculadora avulsa, o catálogo da vitrine, a comparação, o guia público, os estilos e os scripts com nonce. Recusa bases incompatíveis e reaplicação. Mantém catalog80, cart80, o conteúdo do Portal e os outros produtos.
- view.py monta o banner, exemplos, planos, quadro comparativo, oportunidades, adicionais, simulador, links de produtos e FAQ usando os componentes compartilhados. performance.css é restrito à vitrine. performance.js usa somente dados locais e não contém submissões, chamadas de rede ou persistência.
- As decisões de exemplo são independentes e voláteis. Somente a simulação muda. Não há autorização de operação, veiculação, consumo de pedidos ou integração nova. Uma revisão de desempenho da campanha existente consome zero pedidos.
- As duas plataformas calculam o maior entre 20% da mídia e o mínimo escolhido. O simulador arredonda cada parcela ao centavo. Produção ainda em avaliação fica separada do total. Sem valores válidos, a estimativa fica pendente. A apuração real ocorre após o mês integral ativo. Vencimento, pró-rata, suspensão, migração, mínimos de mídia e conciliação dos valores reais exigem validação antes da contratação.

## Testes

Requer o conjunto de testes sintéticos R80 a R106, o diretório do módulo #838 com seu catálogo relativo, Python, Playwright e Chromium local. Não copiar para o repositório o serviço da VPS, dados de contas, segredos ou pacotes privados. Para registrar capturas, defina QA_DIR apontando para um diretório existente. Execute no diretório deste módulo.

```sh
node --check performance.js
CHROMIUM=/caminho/chromium python3 test_dev.py /caminho/qa-r80-r106 /caminho/comercial/dev/comercial/social
```

O conjunto testa oito larguras entre 320 e 1440 px. Em 390, 768 e 1440 px, exercita também as interações, links, teclado, modais, retorno de foco, dois exemplos, FAQ, Faísca, política de conteúdo e ausência de requisições adicionais. Verifica os nove serviços, os quatro aliases e a calculadora separada. O carrinho de teste conserva um pedido legado. O teste de reversão provoca uma falha de HTTPS em memória.

| Meta | Google | Gestão estimada | Ativação |
|---|---|---:|---:|
| Básico, R$ 1.000 | Básico, R$ 1.500 | R$ 500 | R$ 980 |
| Básico, R$ 500 | Básico, R$ 3.000 | R$ 790 | R$ 980 |
| Ampliado, R$ 500 | Básico, R$ 3.000 | R$ 980 | R$ 980 |
| Ampliado, R$ 0 | Avançado, R$ 0 | R$ 950 | R$ 980 |
| Ampliado, R$ 0 | Desligado | R$ 380 | R$ 490 |

Também são verificados dados ausentes e inválidos, centavos, R$ 950 de mídia, cada limite, excedentes, ajuste de um canal sem alterar o outro e R$ 1.960 de produção hipotética fora do total principal.

## Instalação e reversão

A aplicação é manual, exclusiva do Dev e depende da autorização do responsável. Use uma cópia privada do commit conferido. Compare o SHA-256 de SHA256SUMS com o digest comunicado por canal independente. No diretório deste módulo, execute em etapas.

```sh
sha256sum -c SHA256SUMS
python3 -IBu release.py plan
python3 -IBu release.py apply
python3 -IBu release.py verify
```

O plano confere a base ativa com Social 2.5 e Central de Avisos e ensaia o candidato sob a identidade do serviço. A aplicação mantém um backup privado exclusivo em performance839.before, trava atualizações concorrentes e reinicia apenas a Conta Dev. Falha nas verificações de saúde ou HTTPS restaura a versão anterior quando o arquivo ainda é o candidato. Não há alteração de Nginx, migração, integração de anúncios ou disparo financeiro.

Para reverter manualmente, utilize `python3 -IBu release.py back` no mesmo diretório e commit. A rotina recusa sobrescrever uma revisão posterior e verifica a resposta anterior. Nesse caso, reaplique a correção numa nova versão compatível após revisão. Os testes locais não atestam instalação ou homologação de campanhas.
