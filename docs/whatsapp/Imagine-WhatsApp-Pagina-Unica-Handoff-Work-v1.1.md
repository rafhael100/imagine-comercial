# Imagine WhatsApp — Handoff da página comercial única v0.19 para o Work

**Data:** 24/12/2026  
**Estado:** nova orientação visual aprovada pelo usuário nesta conversa; implementação/publicação no Dev ainda não confirmada.  
**Rota Dev alvo:** https://comercial-dev.imaginecomunica.com.br/servicos/imagine-whatsapp/  
**Referência visual exata a anexar ao Work:** `Imagine_WhatsApp_Pagina_Comercial_Unica_v019.html` (prévia independente produzida e revista em 24/12/2026).  
**Tarefa de implementação existente:** https://github.com/rafhael100/imagine-comercial/issues/837

## 1. Decisão atual e precedência

O responsável **aprovou a página única v0.19**, que substitui **somente a organização visual/navegação por abas** das vitrines WhatsApp v0.17 e do guia mestre v1.0.

**Portanto:** é obrigatório utilizar **UMA PÁGINA CONTÍNUA**, semelhante às vitrines Imagine CRM e Imagine Social, com **banner de abertura** e prévia ilustrativa da central de atendimento; todas as seções aparecem por rolagem vertical. O menu superior pode usar **âncoras**; **NÃO** voltar às cinco abas que escondem os outros painéis.

A decisão de página única não revoga preços, benefícios, limites, integrações, contagem, segurança, status de homologação ou separação de custos da documentação v0.17/v1.0, salvo alteração expressa posterior.

**Fontes de autoridade para cada dimensão:**
1. Layout, ordem e UX: prévia **v0.19** anexada + este handoff.
2. Preços, capacidades, exceções e simulador: [Guia Mestre de Implementação v1.0](Imagine-WhatsApp-Guia-Mestre-Implementacao-Work-v1.0.md), [Vitrine v0.17](Imagine-WhatsApp-Vitrine-Comercial-Work-v0.17.md) para conteúdo funcional e [Estrutura Comercial v0.13] da Biblioteca.
3. Riscos de campanha, consentimento, envios, descadastro e falhas: [Saúde dos Contatos v1.0](Imagine-WhatsApp-Protecao-de-Envios-e-Saude-dos-Contatos-Work-v1.0.md).
4. Agentes: contrato e preços no Imagine Agentes de IA, não no WhatsApp; o Operador de Voz do WhatsApp é serviço específico, sem licença redundante para o mesmo diálogo.
5. Código/ambiente ativo: verificar na VPS Dev/projeto comercial existente antes de modificar. Documentos e protótipos **não** comprovam deploy.

## 2. Estrutura visual exata da página única

Preservar aparência Imagine já aprovada: laranja **#F9941D**, quase preto **#171B19**, fundo branco/neutros claros, bordas finas, preços fáceis de comparar, tipografia Manrope/DM Sans ou recursos da aplicação existente; sem tema azul-escuro, blocos pesados ou gradientes chamativos.

**Banner inicial**: headline de valor, benefícios objetivos, CTA de conhecer planos e visual ilustrativo da central de atendimento com conversas, equipes/status e operação organizada; dados claramente fictícios. O conteúdo não deve sugerir atividade operacional real.

**Seções na ordem da prévia**:
- Banner de abertura e visual da central.
1. `#recursos` — Atendimento em equipe, departamentos, chatbot visual, respostas automáticas locais, etiquetas, campanhas, agendamentos/tarefas e integração com os demais Imagine, com linguagem de benefício.
2. `#como-funciona` — Contratar, conectar WhatsApp com permissões, preparar a operação e acompanhar equipe/automação.
3. `#planos` — Três cartões completos de benefícios e comparativo técnico expansível com explicações `i/!`.
4. `#jornadas` — Exemplos orientados a resultado, como primeiro atendimento, encaminhamento, acompanhamento e campanhas, com os requisitos de cada ação.
5. `#adicionais` — Extras em categorias e estado `definido / proposta / a confirmar`.
6. `#simulador` — Composição dos preços, implantação única e externos separados.
7. `#integracoes` — Imagine CRM, Imagine Agentes, API externa para sistema próprio, demais conectores quando homologados.
8. `#duvidas` — Perguntas frequentes, diferença entre agenda vs. pessoas/mês, chatbot sem créditos vs. agente generativo, voz vs. ligações humanas, campanhas, limites e Meta.

Usar menu fixo ou navegação por âncoras com `scroll-margin-top` para não esconder títulos; manter navegação por teclado, foco visível e não forçar rolagem horizontal da página. No mobile, banner e cards devem empilhar-se.

## 3. Planos e contagem comercial

| Recurso | Essencial | Profissional | Escala |
|---|---:|---:|---:|
| Mensalidade | **R$ 499** | **R$ 999** | **R$ 1.490** |
| Números WhatsApp incluídos | 1 | 1 | 1 |
| Usuários / departamentos | 3 / 2 | 8 / 5 | 20 / 10 |
| Pessoas com mensagens/mês | 500 | 2.000 | 7.500 |
| Fichas na agenda de contatos | 5.000 | 20.000 | 100.000 |
| Chatbot visual — fluxos ativos | 3 | 15 | 50 |
| Memória local de respostas automáticas | 100 | 500 | 2.000 |
| Automações internas por ciclo | 1.000 | 5.000 | 20.000 |
| Campanhas simultâneas | 1 | 3 | 10 |
| Pesquisa de satisfação | Não prevista | Proposta | Proposta |
| Distribuição automática por equipe | Não prevista | Proposta | Proposta |

**Benefícios a destacar nos cartões**: central em equipe, chatbot com regras, memória local, campanhas, organização de respostas, tarefas e retornos e conexões Imagine — o cliente não deve enxergar só cotas numéricas. Nos cartões, destacar resultados de automação; medição técnica no comparativo e no ícone informativo, como ocorreu na prévia.

**Implementação única: R$ 790**, exibir *uma vez* abaixo dos três cartões (no simulador repetir apenas como linha contábil). **Tarifas Meta não incluídas**.

**Diferenciar capacidade:** cadastro na agenda **não** equivale a pessoas distintas com mensagens no ciclo. As mensagens recebidas válidas ou mensagens entregues contam conforme regra de deduplicação vigente. Não vender 20.000 contatos armazenados como 20.000 pessoas movimentadas por mês.

**Estado da funcionalidade:** modelos/limites e recursos marcados como propostos no guia permanecem marcados, sem afirmar homologação.

## 4. Adicionais — preços conhecidos versus propostos

**Definições de preço existentes**:
- Número adicional: **R$ 290/mês por número**; não multiplica cotas do plano-base.
- Ligações com colaboradores: **R$ 190/mês por número habilitado**; número deve estar contratado.
- Operador de Voz IA para chamadas recebidas no WhatsApp: **R$ 590/mês**; custos, minutos/ativação específicos permanecem sujeitos à confirmação e à compatibilidade contratual; não é telefonia convencional.
- Transcrição de áudios do chat: **R$ 89/mês**.
- API de mensagens para ERP/sistema próprio: **R$ 490/mês por sistema integrado**, com **10.000 envios/mês daquele sistema**; cada sistema tem franquia independente, não gera direito a envio irrestrito pela Meta e não é taxa de integração nativa Imagine.
- Agente de IA **para mensagens**: **contratação pelo Imagine Agentes de IA**, sem mensalidade inventada no WhatsApp e sem cobrança de uma segunda licença pelo vínculo.

**Propostas ainda não aprovadas**: usuários extras, mais pessoas com mensagens/mês, agenda extra, memória local extra, fluxos/chatbot, automações adicionais, armazenamento/retenção, ativação de voz, minutos extras e limites específicos de minutos. Referências do guia podem ser apresentadas **como propostas em avaliação**, jamais como preços vigentes.

No simulador: separar **(a) mensalidade-base**, **(b) adicionais recorrentes de valor conhecido**, **(c) valores pontuais**, **(d) R$ 790 de implementação**, **(e) adicionais propostos e valores externos ainda não definidos**, **(f) tarifas Meta**. Não somar um adicional de preço desconhecido como R$ 0 nem dizer que o total é definitivo.

## 5. Regras de simulação e UX

- Escolher plano deve atualizar o simulador e permitir rolar diretamente ao resumo, preservando extras previamente selecionados.
- Escolher adicional conhecido deve atualizar valor, quantidade e resumo.
- Exemplos a testar: Profissional R$ 999/mês e R$ 1.789 primeiro ciclo; Essencial + API R$ 989/mês, primeiro ciclo R$ 1.779; Profissional + Voz IA R$ 1.589/mês, primeiro ciclo R$ 2.379 **sem eventual ativação específica**; Profissional + Voz IA + API R$ 2.079/mês, primeiro ciclo R$ 2.869 **sem eventual ativação específica**.
- Ligações com equipe só podem ser selecionadas para números efetivamente incluídos/contratados.
- Diferenciar seleção de uma opção comercial de efetiva contratação/ativação. Simulador é **inerte**, sem checkout, API, Meta ou pagamento reais.
- Modais `i/!` com exemplos claros e suporte a teclado/Escape, com foco acessível; comparação pode iniciar fechada, **mas** informações principais dos cartões permanecem visíveis.
- A tabela e FAQ devem deixar claros tarifas Meta, limites de pessoas, campanhas, saúde dos contatos e casos em que necessita outro produto.

## 6. Integração e segurança

- Imagine CRM e Imagine Agentes de IA são integrações nativas sem taxa de conexão; cada assinatura e direito continuam separados.
- Chatbot de regras e memória local **não** são licença de IA generativa; IA de mensagens contratada centralmente no Agentes.
- O WhatsApp é dono do canal, seus webhooks, opt-in, regras da Meta, campanhas, atendimento, ligações e automações locais.
- A criação da vitrine **não autoriza** mudança nas credenciais Meta, números comerciais, campanhas, chamadas, mensagens reais ou produção.
- Para APIs e campanhas, preservar regras de destinatários elegíveis, opt-out, retenção, validação de template, idempotência, estado real de entrega e falhas temporárias/permanentes. Saúde dos Contatos só pode ser descrita como operacional depois de teste e homologação.

## 7. Plano de trabalho do Work

**Etapa 0 — Verificação de realidade:** abrir a página Dev ativa, verificar código-fonte real, framework, versão, assets, componentes, repositório, contratos e mecanismo de deploy. A v0.19 é uma prévia aprovada, não o código a ser copiado cegamente. Registrar backup e rollback.

**Etapa 1 — Adaptação visual controlada:** integrar banner inicial e oito seções ao aplicativo Comercial existente, preservando layout, links, CSS, Imagine Conta, navegação e acessibilidade. Remover dependência de cinco abas para exibir o conteúdo; substituir as âncoras de tabs por rolagem da página.

**Etapa 2 — Catálogo e simulador:** alinhar fonte de preços/capacidades à documentação, diferenciar estados definidos/propostos; implementar cálculo e informações de preço externo; não alterar faturamento/contratos antigos sem decisão separada.

**Etapa 3 — Validação de UX:** testar 1440/1365 px, 768 px e 390/375 px; navegação por âncora, foco, modais, formulários, acionamentos, comparação, simulador, campanhas, áudio/voz e estados propostos. Não testar chamadas nem envios reais para homologar somente a vitrine.

**Etapa 4 — Publicação Dev autorizada:** fazer deploy **apenas no ambiente especificamente autorizado**, verificar resposta real da página e entregar URL, commit/PR, evidências, pendências e rollback. Produção, dados reais, custos, APIs e operações externas requerem autorização própria.

## 8. Critérios finais de aceite

- Página única real com banner + oito seções em rolagem, sem abas escondendo conteúdo.
- Alinhamento visual com CRM e Social, laranja Imagine e superfícies claras, desktop/mobile sem overflow horizontal.
- Preços/capacidades corretos, benefícios no cartão, implementação única e Meta separada.
- Distinção clara de chatbot local vs. agente generativo, voz IA vs. ligações humanas, API externa paga vs. conexão Imagine gratuita.
- Conteúdo dos exemplos de automação em linguagem de benefício; detalhes técnicos disponíveis sem poluir cards.
- Simulador calcula exemplos de referência e discrimina itens pendentes; não dispara checkout.
- Interfaces e componentes reais preservados, sem alteração de contratos existentes, publicação real no Meta ou produção.
- Evidências reais de todos os testes e URL verificada; estados **previsto / implementado / testado / publicado** separados.

**Status da v0.19:** layout aprovado pelo usuário; arquivo HTML de prévia criado e testado localmente; ainda não comprova implantação na página Comercial Dev nem homologação de funcionalidades.
