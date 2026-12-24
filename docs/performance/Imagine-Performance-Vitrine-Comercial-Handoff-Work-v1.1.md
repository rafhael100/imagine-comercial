# Imagine Performance — handoff da página Comercial unificada ao Work

**Versão:** v1.1  
**Data:** 24/12/2026 (Brasil)  
**Destino:** https://comercial-dev.imaginecomunica.com.br/servicos/anuncios-patrocinados/  
**Referência visual anexada:** `Imagine_Performance_Comercial_Unificada_v01.html`  
**Estado:** orientação de implementação da vitrine; não comprova alteração da página Dev, ativação de cobrança, acesso a plataformas de anúncios ou veiculação de campanhas.

## 1. Objetivo e precedência

Implementar a página de **Imagine Performance — Anúncios Patrocinados**, utilizando a **página contínua v0.1** apresentada nesta conversa e a identidade Imagine, sem substituir a aplicação Comercial existente por HTML independente. A prévia é referência visual de UX e de cálculos; o Work deve identificar a fonte real da página e reutilizar componentes.

**Fontes de negócio:**
- [Pacotes aprovados e Guia Work do Performance](https://github.com/rafhael100/imagine-performance-ai/blob/main/docs/performance-ai/PERF-COM-2026-12-23-PACOTES-APROVADOS-GUIA-WORK.md) — catálogo, regras, revisão de desempenho e testes.
- `Imagine-Performance-Modelo-Comercial-190-2026-12-23-v0.2.md` — arquivo da conversa, com decisões mais recentes que substituem o piso histórico de R$170.
- [Repertório de solicitações](https://github.com/rafhael100/imagine-performance-ai/blob/main/docs/performance-ai/solicitacoes/README.md) e [Central de Oportunidades](https://github.com/rafhael100/imagine-performance-ai/blob/main/docs/performance-ai/solicitacoes/OPORTUNIDADES.md).
- O acervo e as decisões técnicas em `rafhael100/imagine-performance-ai`; os componentes e catálogos existentes em Imagine Comercial/Portal.
- Layout e design de referência dos demais produtos Imagine, especialmente CRM, Social e WhatsApp página única v0.19.

**Regra de precedência:** os pacotes de R$190/380/570 da revisão mais recente **substituem para novas definições** a estrutura anterior com piso R$170. Não reajustar automaticamente contratos ou faturas existentes. Preços de produção e novos canais permanecem em avaliação.

## 2. Estrutura da apresentação

Manter identidade aprovada: laranja `#F9941D`, quase preto `#171B19`, branco/neutros, Manrope/DM Sans quando disponíveis; cards leves, sem tema azul nem poluição visual. Página **única, vertical**, com:
1. **Banner/hero** de gestão de anúncios, proposta de valor, CTAs e painel ilustrativo com dados fictícios.
2. **Benefícios/recursos**: planejamento, segmentação, acompanhamento, otimização, relatórios e operação com IA/Faísca.
3. **Como funciona**: cliente escolhe canais/pacotes, define verba e objetivos, conecta contas próprias, aprova escopo e criativos, a Imagine acompanha, apresenta relatórios e oportunidades.
4. **Plataformas**: Meta Ads e Google Ads, com canais separados; LinkedIn Ads e anúncios no ChatGPT como **em avaliação**, sem promessa de contratação, entrega ou acesso ativo.
5. **Três pacotes** Básico, Ampliado, Avançado, com benefícios e todos os cinco limites claramente visíveis.
6. **Comparação detalhada**, glossário e botões `i/!` para campanhas, grupos/conjuntos, anúncios, ofertas, pedidos, custo de mídia e gestão.
7. **Jornadas/acompanhamento inteligente**: explicar revisão de desempenho e otimizações incluídas, distinguindo novas demandas comerciais.
8. **Central de Oportunidades**: exemplos de recomendações, evidências, impacto, aprovação/recusa; demonstração sem execução real.
9. **Produção criativa opcional**: pacotes de artes e vídeos como **valores propostos, não homologados**, sem inclusão automática nos honorários.
10. **Simulador**: escolha independente por Meta/Google, estimativa de mídia, gestão, ativação e produção separadas, recomendação por capacidade.
11. **Integrações**: CRM, Sites, WhatsApp, Imagine Agentes de IA e demais conectores quando homologados, sem cobrar uma segunda licença pela conexão nativa.
12. **FAQ**: explicar 20%, mínimo, Meta = Facebook + Instagram, diferença entre mídia e honorários, aprovação, capacidade e limites.

Pode usar âncoras de menu superior; todo conteúdo principal deve permanecer visível ao rolar, **sem abas que escondam seções**. Responsivo para 1440/1365/768/390/375px, com teclado, foco, contraste e sem rolagem horizontal indesejada.

## 3. Planos comerciais aprovados — por plataforma

| Capacidade sob gestão | Básico | Ampliado | Avançado |
|---|---:|---:|---:|
| Campanhas padrão | 2 | 4 | 6 |
| Grupos/conjuntos agregados | 6 | 12 | 18 |
| Anúncios agregados | 18 | 36 | 54 |
| Produtos/serviços/promoções simultâneos (ofertas) | 2 | 4 | 6 |
| Pedidos consolidados de alteração comercial por mês | 2 | 4 | 6 |
| Piso mensal de honorários Imagine | **R$ 190** | **R$ 380** | **R$ 570** |

**Por plataforma em mês integral:** `gestão = máximo(piso do pacote daquela plataforma; 20% × gasto real confirmado em mídia daquela plataforma)`. Calcula Meta e Google individualmente e depois soma; o piso **substitui**, não soma, o percentual.

- Meta Ads = Facebook e Instagram como uma plataforma comercial.
- Google Ads = uma plataforma; modalidades Pesquisa/Display/YouTube são funções técnicas, não três cobranças de ativação.
- Um cliente pode contratar Básico Meta e Ampliado Google.
- **Ativação única:** R$ 490 por plataforma; Meta + Google = R$ 980. Não repetir por upgrade simples de capacidade.
- **Mídia:** paga diretamente à Meta/Google, não é receita da Imagine e não integra honorários.
- **Honorários de gestão:** apuração posterior ao mês civil com gasto real comprovado, não necessariamente igual à previsão de mídia.
- Gasto **real confirmado igual a zero** no mês integral ativo aplica o piso. **Dado ausente não é zero** e não autoriza apurar valor definitivo.
- Mês parcial, suspensão, cancelamento, vencimento, contestação e política de migração ainda estão pendentes.
- Mínimos históricos de mídia Meta R$ 700 e Google R$ 1.000 **precisam de reconciliação**; simulações abaixo disso não autorizam checkout comercial abaixo do mínimo.
- Campanhas/grupos/anúncios/ofertas são capacidade simultânea mantida sob gestão; os pedidos são medidos por ciclo mensal. **18 anúncios não significam 18 artes novas.**

## 4. Simulador e indicação de plano

Permitir ativar/desativar Meta e Google, escolher separadamente Básico/Ampliado/Avançado, informar verba prevista por plataforma (ex.: R$ 1.000 e R$ 1.500), visualizar o impacto da gestão e confrontar os cinco limites da operação.

**Separar claramente:** mídia nas plataformas; gestão Imagine **estimada**; ativação **única**; produção opcional **em avaliação**; total ilustrativo de custo (não uma única fatura). Não antecipar honorários antes da apuração; informações com escopo ainda aberto não podem aparecer como preço contratado.

**Cenários obrigatórios:**
- Meta Básico R$ 1.000 + Google Básico R$ 1.500 → gestão R$ 200 + R$ 300 = **R$ 500**, mídia R$ 2.500 e ativação R$ 980.
- Meta Básico R$ 500 + Google Básico R$ 3.000 → gestão R$ 190 + R$ 600 = **R$ 790**.
- Meta Ampliado R$ 500 + Google Básico R$ 3.000 → gestão R$ 380 + R$ 600 = **R$ 980**.
- Meta Ampliado e Google Avançado com gastos confirmados zero em mês integral → pisos R$ 380 + R$ 570 = **R$ 950**.
- Desativar Google reduz ativação calculada de R$ 980 para R$ 490.
- Exigir 3 campanhas ou 8 grupos/conjuntos recomenda ao menos Ampliado; 5 campanhas recomenda Avançado; **19 grupos** excedem Avançado e pedem orçamento personalizado. O recomendador **não aplica upgrade automático**.

Explicações de capacidade e faturamento em botões acessíveis, com destaque para **o resultado que o pacote entrega** e não apenas contadores técnicos. Alterar apenas um pacote não pode modificar o outro.

## 5. Benefícios e operações de IA — sem promessas indevidas

- Operação online por agentes de IA da Imagine e Faísca, dentro dos acessos e regras autorizados; sem reuniões humanas rotineiras.
- Gestão inclui análise e otimização regulares. **“Minha campanha não está dando resultado”** abre revisão de desempenho **incluída na gestão**, com **zero pedidos comerciais** consumidos, inclusive quando envolve duas plataformas.
- Alterações comerciais independentes (nova oferta, promoção ou condição de produto) têm enquadramento próprio, por oferta/plataforma afetada, com escopo/contagem informados antes de iniciar.
- Correções de erros da Imagine, explicações de resultados, reabertura de reclamação, pausa e redução de verba não consomem pedidos comerciais.
- Central de Oportunidades: apresentar hipótese, dados, ação sugerida, impacto financeiro e escolha do cliente. Aceite de otimização prevista não se converte em cobrança de novo pedido.
- **Nenhum agente** aumenta verba, publica anúncios, troca finalidade, habilita novo canal, contrata produção ou aprova pagamento sem permissão/aceite correspondente.
- Dados de resultado indisponíveis = pendente/inconclusivo, nunca zero presumido. Não prometer conversões ou vendas.

## 6. Adicionais e canais que continuam propostos

**Produção criativa para Performance — propostas em estudo, não aprovadas para cobrança:**
- Artes 4/6/8: R$ 340 / R$ 490 / R$ 640 por mês.
- Vídeos curtos 2/4/6: R$ 480 / R$ 920 / R$ 1.320 por mês.

Não somar como contrato aprovado ao total principal, nem embutir artes/vídeos automaticamente na gestão. Evitar cobrança duplicada de conteúdo já produzido/pago no Imagine Social.

**LinkedIn Ads e ChatGPT Ads:** mostrar como expansão **em avaliação**. A demonstração pode permitir uma comparação hipotética, mas não oferecer checkout, pacote, piso ou API operacional como se estivessem homologados. Escopos, permissões, faturamento e capacidades precisam de validação específica; alterações de plataforma e API podem ocorrer.

## 7. Execução recomendada para Work

**Fase 0 — auditar a realidade:** localizar página ativa, repositório/framework, branch, componentes, estilos, catálogo e simulador, login/SSO, ambientes e fluxo de publicação. A documentação histórica não substitui o estado real do Dev. Registrar versão/backup e caminho de rollback.

**Fase 1 — adaptar a vitrine:** implementar no código existente o banner, seções, três pacotes, comparativo, materiais, Central de Oportunidades ilustrativa e simulador, conforme arquivo v0.1. Não copiar HTML standalone diretamente para produção.

**Fase 2 — alinhar regras de negócio:** revisar catálogo de preços e capacidades com as definições aprovadas; separar demonstração de contratação, validade dos contratos existentes e condições pendentes. Não alterar cobrança vigente sem autorização específica.

**Fase 3 — testar:** desktop/tablet/mobile, links e âncoras, modais, foco/teclado, acessibilidade, cálculos independentes por plataforma, pisos, propostas de produção, recomendador e estados desconhecidos. Testes com dados fictícios e sem conectar contas Meta/Google reais apenas para validar a vitrine.

**Fase 4 — publicar somente em Dev autorizado:** registrar commit/PR, URL verificada, screenshots e evidências, rollback e pendências. Sem produção, veiculação, gastos reais, migrações de risco, troca de credenciais ou novas cobranças sem autorização específica.

## 8. Critérios de aceite e relatório ao titular

- Página única com banner e seções acessíveis, nos componentes da aplicação.
- Três pacotes, cinco limites e pisos de R$ 190/380/570 corretos, Meta e Google independentes.
- Cálculo de 20% e piso sem dupla cobrança; mídia paga diretamente, ativação separada de R$ 490 por plataforma.
- Os cenários de cálculo e recomendação da seção 4 reproduzidos em testes reais.
- Revisão de desempenho com consumo zero de pedidos e tratamento correto de novas promoções.
- Materiais criativos e novos canais marcados como não homologados; nenhuma cobrança implícita.
- Integrações e independência dos demais produtos Imagine respeitadas.
- Contratos/planos anteriores preservados, sem dados cruzados entre clientes.
- Evidência do que está **documentado / implementado / testado / publicado** separadamente.

**Estado desta orientação:** documentação de entrega para o Work; não significa publicação da nova vitrine na VPS Dev, integração de Ads ou operação financeira habilitada.
