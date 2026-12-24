# Imagine Social — Handoff de implementação da vitrine comercial

**Versão:** 1.1 · **Data:** 24/12/2026 (America/Sao_Paulo)  
**Produto:** Imagine Social / Gestão de Redes Sociais  
**Página de destino (Dev):** https://comercial-dev.imaginecomunica.com.br/servicos/gestao-de-redes-sociais/  
**Referência visual da conversa:** `Imagine_Social_Gestao_de_Redes_Sociais_Comercial_v01.html`  
**Estado:** instrução para o Work implementar/validar no ambiente Dev autorizado. A prévia HTML é demonstração, **não** é código validado da aplicação Dev. Não representa implantação em produção, alteração de faturamento ou publicação em redes.

## 1. Fontes normativas e precedência

- [Imagine Social — Definição comercial v1.0 aprovada em 23/12/2026](Imagine-Social-Definicao-Comercial-v1.0.md)
- [Catálogo estruturado v1.0, valores em centavos](Imagine-Social-Catalogo-v1.0.json)
- [LinkedIn e Google Perfil da Empresa — implementação futura](Imagine-Social-LinkedIn-Google-Implementacao-Work-v1.0.md)

O Work deve verificar divergências entre o catálogo e a definição comercial antes de modificar a aplicação. A fonte comercial aprovada tem precedência sobre preços legados de homologação. Os exemplos visuais da prévia não substituem regras contratuais nem confirmação de capacidade técnica.

## 2. Meta da implantação

**Integrar** à página Comercial Dev existente a apresentação e os comportamentos da prévia v0.1, mantendo navegação, estilos, login, componentes, acessibilidade, integrações e rotas já aprovados. **Não substituir a aplicação por HTML standalone** nem remover funcionalidades existentes.

A página deve explicar claramente o serviço: planejamento de conteúdo, criação por agentes, revisão de qualidade independente, aprovação expressa do cliente, agendamento, publicação confirmada por rede e relatório. Faísca orienta o briefing e o acompanhamento. Não prometer produção presencial, reuniões humanas ou resultados garantidos.

Preservar a identidade Imagine: laranja `#F9941D`, escuro `#171B19`, superfícies claras, hierarquia limpa, cartões e CTAs consistentes com os demais produtos.

## 3. Planos e preços aprovados

| Recurso por mês | Presença | Crescimento (Recomendado) | Autoridade |
|---|---:|---:|---:|
| Mensalidade | R$ 890 | R$ 1.490 | R$ 2.290 |
| Conteúdos originais do feed | 8 | 12 | 16 |
| Artes estáticas (dentro do total) | 6 | 6 | 8 |
| Carrosséis (dentro do total) | 2 | 4 | 4 |
| Reels (dentro do total) | 0 | 2 | 4 |
| Stories derivados (telas além do feed) | 4 | 8 | 12 |
| Rodadas consolidadas de ajustes/peça | 1 | 1 | 2 |
| Planejamento editorial | Mensal | Mensal | Mensal + campanhas temáticas |
| Acompanhamento | Resumo mensal | Análise e recomendações mensais | Análise mensal + revisão quinzenal das campanhas |
| Implantação única por marca | R$ 490 | R$ 490 | R$ 490 |
| Primeira cobrança sem adicionais | R$ 1.380 | R$ 1.980 | R$ 2.780 |

Base: **uma marca, 1 perfil Instagram e 1 página Facebook** com a mesma linha editorial. Uma criação enviada para os dois canais conta como **1 conteúdo original**, mas tem **2 tentativas/estados de publicação por rede**. Não somar uma publicação por canal como criação nova.

Limites de formato: carrossel de até 5 telas contando capa; Story contado por tela derivada do conteúdo do mês; Reel final de até 45 segundos, a partir de até 5 minutos de material organizado por vídeo, sem filmagem presencial. Formatos não são livremente intercambiáveis; as composições são fixas salvo nova regra comercial aprovada.

A implantação e a primeira mensalidade são cobradas **antecipadamente**, antes de produção; ciclos seguintes antecipados. Planejamento inicial de 90 dias não cria fidelidade mínima de 90 dias. Não transplantar a carência de 90 dias de outros produtos.

## 4. Adicionais aprovados e seus limites

| Item | Preço | Tipo |
|---|---:|---|
| Arte estática extra com legenda | R$ 90 | Avulso por peça |
| Carrossel extra de até 5 telas | R$ 160 | Avulso por peça |
| Reel extra até 45s | R$ 250 | Avulso por peça |
| Pacote de 4 telas de Stories derivados | R$ 120 | Avulso por pacote |
| Distribuição em perfil extra da mesma marca | A partir de R$ 250/mês | Preço final após escopo/aceite |
| Gestão de comentários públicos por agentes | A partir de R$ 790/mês | Preço final após escopo/aceite |

Gestão de comentários: referência de uma verificação por dia útil e até 100 respostas públicas/mês; não representa monitoramento 24/7, mensagens privadas, SAC, gestão de crise ou plantão. Valores “a partir de” **não** podem ser somados como total definitivo pelo simulador e exigem proposta de escopo e aceite.

Nenhum adicional é contratado por sugestão de agente de IA sem aceite expresso do cliente. Não criar cobrança automática nem usar valores de documentos antigos ou testes como preço vigente.

## 5. Estrutura de UX da página

1. Introdução com valor comercial e calendário editorial ilustrativo, sem fazer parecer que são publicações reais.
2. Diferenciais da operação com agentes da Imagine e Faísca, sem exigir assinatura separada de Imagine Agentes para o fluxo básico Social.
3. Jornada do cliente: briefing → pauta/estratégia → criação → revisão independente → aprovação → programação → publicação e conferência por rede → análise de resultados.
4. Três cartões de planos, Crescimento em evidência; composição e preço visíveis no próprio cartão, implantação única exibida fora dos cartões com clareza.
5. Comparação expandida com **18 itens de ajuda `!`** na referência v0.1: explicações compreensíveis sobre formatos, contagem, direitos, canais e ajustes.
6. Adicionais em categorias, com unidades, preços e restrições.
7. Simulador interativo e inerte: plano, quantidade de extras fixos, mensalidade recorrente, implantação, total inicial, total de avulsos; adicionais “a partir de” geram solicitação de orçamento, sem serem adicionados como valores definitivos.
8. Integrações: Instagram/Facebook como escopo-base; LinkedIn Company Pages e Google Perfil da Empresa como **expansão em planejamento** e não inclusos automaticamente, dependendo de API, permissões, homologação, formato e preço.
9. FAQ esclarecendo 1 original ≠ 2 publicações, aprovação prévia, formatos, implantação, ausência de reuniões e separação de Social de Performance, WhatsApp, CRM e Agentes.

**Design responsivo:** desktop/tablet/celular, sem rolagem horizontal indevida, com controles acessíveis ao teclado, contraste, modais e indicativos de foco.

## 6. Regras operacionais críticas

- O conteúdo somente é enviado após **aprovação expressa** do cliente para aquela versão, arquivo/legenda, canal/destino e programação; silêncio não é aprovação. Referência de retorno: 2 dias úteis, com pendência e reagendamento quando preciso.
- Mudou peça, legenda, destino ou programação fora da autorização originalmente concedida? Exigir nova confirmação. Correção de erro da Imagine não consome rodada.
- Separar conteúdo planejado, aprovado, agendado, publicado, falho e pendente **por canal**, com recibo/ID/link remoto confirmado.
- API aceita/agendamento registrado não é prova de publicação; retorno do provedor e reconciliação são necessários.
- Falha no Facebook não apaga publicação confirmada no Instagram; não repetir uma publicação concluída sem conciliação e controle de duplicidade.
- Informações faltantes ficam pendentes; dados não observados não são “zero”.
- Não executar login, alterações de credenciais, mensagens, posts, campanhas ou pagamentos reais apenas para testar a vitrine.
- LinkedIn e Google não recebem publicidade de inclusão comercial antes de homologação; verificar documentação específica.
- Integrações nativas autorizadas com Imagine Conta/Portal/Financeiro e produtos Imagine sem duplicação de licenças, mas contratos dos demais serviços são independentes.

## 7. Ordem de execução no Work

**Fase 0 — diagnóstico:** navegar e inspecionar a página real e seus componentes, identificar repositórios/branches ativos, catálogo de planos, estado dos produtos Social/Comercial/Portal, autenticação, contratos existentes e eventuais diferenças em relação à prévia. Produzir matriz de pronta/parcial/ausente.

**Fase 1 — vitrine Dev:** adaptar a página real preservando o layout, inserir cartões/preços/ajuda/integrações/FAQ e simulador. Testar a página com dados fictícios, sem checkout real.

**Fase 2 — coerência comercial:** preparar mapeamento de catálogo versionado/entitlements para os planos e adicionais; verificar regras de preços e primeira cobrança, sem alterar contratos vigentes automaticamente.

**Fase 3 — fluxo operacional:** auditar Social/Portal existente e, somente onde autorizado, completar integração de briefing, revisão, aprovação e conferência de publicação. Testes preferencialmente isolados ou com contas de homologação expressamente autorizadas, sem posts não autorizados.

**Fase 4 — expansão:** planejar LinkedIn/Google conforme seus próprios requisitos e as decisões comerciais ainda abertas, sem anunciar funcionalidade não homologada.

## 8. Critérios de aceite e entrega

- Exibir exatos R$ 890/R$ 1.490/R$ 2.290 e R$ 490 de implantação; 8/12/16 criações compostas corretamente, com Stories e Reels separados.
- Crescimento recomendado; cartão responsivo, 18 explicações acionáveis, navegação acessível, filtros/FAQ, simulador correto.
- Total inicial: R$ 1.380/R$ 1.980/R$ 2.780, sem adicionais; adicional Reel R$ 250 só no avulso; extras recorrentes “a partir de” nunca fechados automaticamente.
- Um original para FB/Instagram permanece um original; publicação monitorada por destino; aprovação sempre por versão e canal.
- Nenhuma promessa de reuniões humanas, mídia paga incluída, quantidade ilimitada, post automático sem aceite ou LinkedIn/Google já inclusos.
- Conferir Desktop 1440 px e celular ~390 px, teclado, acessibilidade, links, modais, não haver erros JS ou rolagem lateral.
- Nenhum contrato histórico alterado. Versionamento e regras de migração verificáveis.
- Registrar arquivos/componentes alterados, commits/PR, evidências de teste, URL Dev, bloqueios, rollback e versão de cada requisito; classificar **proposto**, **implementado**, **testado**, **publicado**.

**Operações sensíveis:** despesas, credenciais, alterações de infraestrutura, migrações, publicação nas redes e produção exigem autorização válida e específica. Este handoff não a substitui.
