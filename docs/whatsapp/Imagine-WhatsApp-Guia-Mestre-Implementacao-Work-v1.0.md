# Imagine WhatsApp — Guia mestre para execução pelo Work

**Versão:** 1.0 · **Data de consolidação:** 23/12/2026 · **Fuso:** America/Sao_Paulo  
**Objeto:** aplicar ao projeto existente a vitrine comercial aprovada visualmente na prévia **v0.17**, preservando preços, capacidades, regras de integração e identidade Imagine.  
**Status:** **documentação e pacote de handoff**. A criação deste guia **não implanta** a mudança no site hospedado, na VPS Dev ou em produção; não ativa APIs, agentes, ligações, campanhas ou cobranças.

## 1. Decisão final e ordem de autoridade

O resultado esperado não é outra landing page experimental nem um redesenho independente. O Work deve **evoluir o projeto comercial existente**, preservando sua arquitetura, as cinco abas e os recursos da v0.17. As versões v0.14, v0.15 e v0.16 foram rejeitadas em aspectos visuais: página longa, cartões pesados, desvio da identidade Imagine, textos demais e benefícios importantes ocultos. **Não voltar a esses layouts.**

Na interpretação dos requisitos, utilizar nesta ordem:

1. Decisões expressas do titular nos pedidos subsequentes (preços e estrutura comercial).
2. Este guia de execução v1.0, para hierarquia visual, navegação, ordem de implantação e aceitação.
3. [Especificação visual v0.17](https://github.com/rafhael100/imagine-comercial/blob/main/docs/whatsapp/Imagine-WhatsApp-Vitrine-Comercial-Work-v0.17.md), com a **prévia HTML `imagine_whatsapp_vitrine_v017_identidade_imagine.html`**, salva na Biblioteca.
4. **Estrutura comercial v0.13** (`Imagine-WhatsApp-Estrutura-Comercial-2026-12-23-v0.13.md`, na Biblioteca), para capacidades, termos, exceções, cálculo, diferenças entre planos e adicionais.
5. **Integrações/API v0.4**, **Central de Integrações v0.4** e **Contratação central dos Agentes v0.1**, na Biblioteca, para controle de direitos, cobrança única, API, conectores e relacionamento com Imagine CRM/Agentes.
6. [Proteção de envios e Saúde dos Contatos v1.0](https://github.com/rafhael100/imagine-comercial/blob/main/docs/whatsapp/Imagine-WhatsApp-Protecao-de-Envios-e-Saude-dos-Contatos-Work-v1.0.md), como requisito específico de campanhas, automações e API. Esta funcionalidade ainda exige implementação/homologação; não anunciá-la como operacional sem evidências.

**Referências reais da identidade visual:** repositório `rafhael100/imagine-portal` (`portal.css`, `index.html` e `assets/logo-imagine.png`) e o produto Imagine Comercial existente. **Não inventar logotipos ou copiar o estilo de outra marca.**

**Localização:** a demonstração comercial estava publicada separadamente em `https://imagine-whatsapp-demo-20261223.convivialbarge64.chatgpt.site`. A prévia HTML v0.17 da Biblioteca **não a substitui automaticamente**. O repositório `rafhael100/imagine-comercial` é principalmente documental e determina branch isolada/PR draft para código. O Work deve **localizar e confirmar a fonte e o mecanismo de publicação do site ativo** antes de modificá-lo. Não presumir que a publicação hospedada esteja diretamente ligada ao repositório documental.

## 2. Resultado visual: fiel à Imagine e capaz de vender

**Design tokens de referência (confirmados no Portal):**

| Token | Referência | Uso |
|---|---|---|
| Laranja Imagine | `#F9941D` | CTA primário e destaque econômico, sem grandes caixas coloridas |
| Texto | `#171B19` | Títulos, preços e texto principal |
| Fundo | `#FFFFFF` | Superfície principal |
| Neutro leve | `#F7F7F8` | Alternância discreta de seções |
| Texto secundário | `#626262` / `#737373` | Complementos e legendas |
| Contornos | `#E8E8E8` | Separadores finos e bordas |
| Tipografia | **Manrope** (títulos/preços), **DM Sans** (texto), com fallback | Reusar recursos/fontes já adotados se disponíveis |

Estrutura limpa: largura confortável, bom espaço em branco, cartões brancos com bordas finas, preços em primeiro plano, contrastes adequados e botões Imagine. O plano **Profissional** recebe destaque moderado como **“Indicado para equipes”**, não “mais vendido”. **Proibido** voltar ao tema azul-escuro, gradientes decorativos, blocos coloridos grandes, longas descrições nos cartões e excesso de badges.

**Navegação obrigatória por abas — uma visível por vez:** `#planos`, `#adicionais`, `#simulador`, `#integracoes`, `#guia`. Acessíveis por mouse, toque, Tab, Enter/Espaço. Preservar link direto, Voltar/Avançar e seleção de plano/opcionais entre abas. Mobile com barra de abas rolável, sem rolagem horizontal do documento.

## 3. Aba Planos — mostrar os benefícios sem poluição

Três cartões, nessa ordem: **Essencial**, **Profissional** e **Escala**. Em cada cartão: nome, descrição de uma frase curta, **preço mensal dominante**, dois indicadores de capacidade em colunas (“Pessoas com mensagens/mês” e “Cadastros na agenda”), benefícios diretamente visíveis em **linhas curtas**, CTA “Escolher plano” indo ao Simulador.

| Informação | Essencial | Profissional | Escala |
|---|---:|---:|---:|
| **Mensalidade definida** | **R$ 499** | **R$ 999** | **R$ 1.490** |
| Números WhatsApp incluídos | 1 | 1 | 1 |
| Usuários / departamentos | 3 / 2 | 8 / 5 | 20 / 10 |
| **Pessoas com mensagens/mês** | **500** | **2.000** | **7.500** |
| **Cadastros na agenda** | **5.000** | **20.000** | **100.000** |
| Central de atendimento com equipe | Incluída | Incluída | Incluída |
| Agenda de contatos, etiquetas, tarefas | Incluída / tarefas propostas | Incluída / tarefas propostas | Incluída / tarefas propostas |
| Chatbot visual — fluxos ativos | 3 | 15 | 50 |
| Memória local automática — respostas | 100 | 500 | 2.000 |
| Automações — execuções/mês | 1.000 | 5.000 | 20.000 |
| Campanhas simultâneas | 1 | 3 | 10 |
| Agendamento de mensagens e retornos | Proposto | Proposto | Proposto |
| Pesquisa de satisfação | Não prevista | Proposta | Proposta |
| Distribuição automática e acompanhamento de equipe | Não prevista | Proposta | Proposta |
| Integrações nativas Imagine | Sem taxa de conexão | Sem taxa de conexão | Sem taxa de conexão |

**Não esconder** central, tarefas, chatbot, memória, automações, campanhas, agendamento, satisfação (nos dois planos aplicáveis) e integração em uma comparação distante. Usar frases curtas no cartão; detalhes, termos e exemplos só no ícone informativo, comparação expandida ou Guia. No celular, conteúdo empilhado sem fontes diminutas.

**Nota única, logo abaixo dos três cartões:**  
`* Implementação única de R$ 790, cobrada à parte da mensalidade. Tarifas da Meta não incluídas.`  
**Não repetir** a implantação dentro dos três cartões. No Simulador, mostrá-la novamente apenas como linha contábil separada, por transparência da composição.

**Dois medidores diferentes:** “Cadastros na agenda” significa fichas armazenadas. “Pessoas com mensagens/mês” significa pessoas distintas com mensagens recebidas válidas ou mensagem entregue no ciclo. Um mesmo contato conta uma vez naquele ciclo; guardar 20 mil contatos não habilita disparar campanhas para 20 mil sem capacidade mensal. As frases explicativas ficam **somente ao clicar no ícone pequeno `i`**, com exemplos e acessibilidade de teclado — não abaixo de cada número nos cartões.

**Importante:** “agenda de contatos” do WhatsApp é distinta da **agenda de compromissos do Imagine CRM**; não prometer funcionalidades do CRM sem a assinatura e o direito correspondente. Tarefas e agendamentos de retornos seguem o estado de proposta até homologação.

## 4. Aba Adicionais — claramente opcionais, sem duplicidade

Cartões compactos: **nome, “Opcional”, preço quando aprovado, uma linha de benefício, botão Detalhes e ação para simular**. Filtros por tipo: Destaques; IA e atendimento; Números e integrações; Mais capacidade. Não repetir longos parágrafos em todos os cartões.

### 4.1 Mensalidades já definidas pelo titular

| Adicional | Preço definido | Regra comercial |
|---|---:|---|
| **IA para atender chamadas recebidas pelo WhatsApp** — Operador de Voz / Voz Recepção | **R$ 590/mês** | Módulo de voz do Imagine WhatsApp; **não é telefonia comum**. Franquia/ativação ainda propostas; não cobrar segunda licença para o mesmo diálogo de voz incluído. |
| **Ligações com colaboradores da empresa** | **R$ 190/mês por número habilitado** | Adicional independente do operador de IA. Precisa de número WhatsApp já contratado. |
| **Número WhatsApp adicional** | **R$ 290/mês por número extra** | Além de um número incluído em cada plano; não multiplica as franquias do plano-base. |
| **Transcrição de áudios do chat** | **R$ 89/mês** | Conversão de áudio recebido em texto; não equivale a ligações com IA. |
| **API para sistemas externos** | **R$ 490/mês por sistema integrado** | Até **10.000 envios/mês próprios por sistema**, franquias **independentes**. Dois sistemas = R$ 980/mês de API; sem transferência de saldo. |

**IA respondendo mensagens:** mostrar como **Opcional — contratar no Imagine Agentes de IA**. Não adicionar uma mensalidade local fictícia de R$ 149/399/899, nem tratar o valor desconhecido como gratuito. Cliente que já possui agente compatível deve poder conectá-lo sem pagar novamente por essa integração nativa.

### 4.2 Preços, franquias e serviços que continuam **propostos / a validar**

| Opcionais de capacidade e serviços | Proposta anterior (não aprovada como preço final nesta revisão) |
|---|---:|
| Usuário extra / pacote com cinco usuários | R$ 39/mês / R$ 149/mês |
| +1.000 pessoas com mensagens/mês | R$ 99/mês |
| +10.000 cadastros na agenda | R$ 19/mês — **não** aumenta as pessoas com mensagens/mês |
| +5.000 execuções de automação | R$ 69/mês |
| +10 fluxos de chatbot | R$ 49/mês |
| +500 respostas da memória local | R$ 29/mês |
| +10 GB / retenção ampliada | R$ 39/mês / R$ 49/mês |
| Conector externo gerenciado | R$ 99/mês; acesso técnico do conector incluído; não acrescentar API de R$ 490 automaticamente |
| Acompanhamento de configuração | R$ 149/mês, nos limites propostos |
| Minutos adicionais de ligações da equipe | R$ 0,29/min, somente com aceite |
| Minutos adicionais de Operador de Voz / transcrição | R$ 2,50/min / R$ 0,59/min, somente com aceite |
| Bloco de +10.000 envios pela API | R$ 49/bloco por sistema/ciclo, somente após aceite |
| Ativação do Voz Recepção / implantação opcional de número extra | R$ 490 / R$ 190, pagamentos únicos quando aceitos |
| Configuração assistida da API ou de conector / fluxos / FAQ | Valores e escopo segundo estrutura comercial v0.13 |

Os limites de 100 minutos do Voz Recepção, 500 minutos por número de ligações e 100 minutos de transcrição **também permanecem propostos**, sujeitos a teste/aceite. Não confundir preço mensal aprovado com franquia técnica aprovada. Detalhar cada condição no modal antes de simular e no contrato antes de vender.

## 5. Aba Simulador — cálculo transparente

Preencher plano, adicionais por quantidade e opções de implementação. Mostrar: **(1) mensalidade-base, (2) mensalidades opcionais conhecidas, (3) consumo pontual autorizado, (4) implementação WhatsApp R$ 790 uma única vez, (5) outras ativações opcionais em linhas próprias, (6) tarifas Meta separadas e dependentes de estimativa**.

- **Essencial:** R$ 499/mês; primeira composição Imagine conhecida R$ 1.289 com implementação única.
- **Profissional:** R$ 999/mês; primeiro ciclo conhecido R$ 1.789.
- **Escala:** R$ 1.490/mês; primeiro ciclo conhecido R$ 2.280.
- **Essencial + 1 sistema API:** R$ 989/mês; primeiro ciclo conhecido R$ 1.779.
- **Essencial + 2 sistemas API:** R$ 1.479/mês; implantação-base à parte; cada sistema mantém 10.000 envios próprios.
- **Profissional + Voz Recepção:** R$ 1.589/mês; primeiro ciclo Imagine R$ 2.379 **sem** eventual ativação específica; **R$ 2.869** se a ativação de R$ 490 for aceita. Meta à parte.
- **Essencial + 1 número extra + ligações da equipe em 2 números:** R$ 499 + R$ 290 + (2×R$ 190) = R$ 1.169/mês, antes de custos do canal e ativações opcionais.

**IA de mensagens:** não somar R$ 0; marcar “contratação pelo Imagine Agentes de IA — valor externo não incluído; total parcial”. Nunca efetuar contratação silenciosa ao selecionar item no simulador.

Validações: minutos extras apenas por autorização; não habilitar ligações em mais números do que os contratados; números extras não ampliam pessoas/mês; API não amplia limites Meta, contatos ativos ou agenda; a troca de abas não limpa seleções. Atualizar o resumo ao excluir item, restaurar e modificar quantidades. Formatar valores em `pt-BR` e reais. Diferenciar *prévia comercial* de orçamento ou cobrança real.

## 6. Abas Integrações e Guia e dúvidas

**Integrações:** poucas fichas: Imagine CRM (gratuidade da **conexão**, assinatura separada), Imagine Agentes de IA (catálogo/contrato/consumo central), API para ERP/loja (adicional pago). Não misturar assinatura da empresa e franquias de API. Reaproveitar autenticação Imagine Conta e autorizações existentes se aplicável; não realizar integração operacional apenas por alterar a página comercial.

**Guia e dúvidas:** acordeões fechados inicialmente, acessíveis por teclado e toque. Explicar de forma simples: agenda x pessoas/mês; chatbot por regras e memória local x agente generativo; operador de voz com IA x ligações humanas; disponibilidade e aprovação de recursos; mensagens da Meta; campanhas x contatos elegíveis; eventual proteção de falhas e descadastros. Não reintroduzir páginas longas com todas as explicações abertas.

## 7. Fluxos de campanha, segurança e estados

A página deve explicar, sem afirmar implementação operacional não comprovada:

- O cliente com **20.000 contatos na agenda e 2.000 pessoas/mês** **não** tem franquia para movimentar 20.000 destinatários distintos nesse ciclo. Antes de campanha, prever checagem de público elegível, consentimentos, contatos já contados, capacidade restante, tarifa Meta, template, opt-out e número autorizado; oferecer reduzir público, dividir por ciclos ou contratar mais capacidade com aceite.
- A **Saúde dos Contatos** é uma especificação complementar do Work para impedir reenviar indefinidamente a números inválidos/descadastrados; diferenciar falha permanente, falha temporária e indisponibilidade geral da Meta. Não indicar esse motor como ativo sem homologação.
- Resultado incerto após potencial aceitação pela Meta **não** autoriza reenvio cego. Aplicar idempotência, conciliação, fila e retentativas limitadas, com isolamento por empresa; não gerar segunda mensagem ou cobrança pela mesma execução.
- Respeitar limitações técnicas e condições da Meta; jamais prometer entregas ilimitadas ou receitas garantidas.

## 8. Plano de implementação — passos executáveis para Work

**Fase A — Diagnóstico e segurança (sem alterações operacionais)**

1. Identificar a versão atual da demonstração em `https://imagine-whatsapp-demo-20261223.convivialbarge64.chatgpt.site`, seu projeto, repositório **real**, branch, assets, estilos, mecanismo de deploy, feature flags e fluxo do simulador. Não presumir correspondência com `rafhael100/imagine-comercial` (que tem histórico documental).
2. Conferir o design system com `rafhael100/imagine-portal` e com os recursos aprovados do projeto. Confirmar a imagem/logo já homologada.
3. Comparar a página atual, a prévia HTML v0.17 e as especificações anteriores; construir checklist de funcionalidades e dos preços aprovados x propostos. Preservar regras técnicas não tocadas pelo novo layout.

**Fase B — Adaptação controlada do código existente**

4. Criar branch de trabalho e PR **draft** no repositório efetivo se o fluxo GitHub do projeto assim exigir; fazer backup/tag da versão publicada. Não mesclar código cegamente nem substituir o simulador atual por HTML estático. O HTML v0.17 serve como **referência visual e comportamental**, não como migração obrigatória integral.
5. Aplicar tokens reais, grid responsivo, componentes de cartão e navegação por abas. Preservar os recursos visíveis nos planos, nota única de implementação e modais acessíveis.
6. Refatorar dados de plano e adicionais para uma fonte consistente com estado explícito `definido`, `proposto` ou `a_confirmar`; não duplicar constantes ou desalinhar a comparação e o simulador.
7. Ajustar opções e cálculos; valores de agentes centralizados; itens selecionados mantêm estado entre abas; nenhum botão demonstrativo inicia pagamento/envio.
8. Conferir links e placeholders de integração; não criar permissão nova, expor segredo, emitir token, alterar conta Meta ou ligar número real.

**Fase C — Teste e homologação da interface**

9. Testar desktop **1440 px** e **1365 px**; tablet **768 px**; mobile **390 px** e **375 px**. Não permitir rolagem horizontal no documento, cortes de texto, abas escondidas sem rolagem acessível ou CTAs inacessíveis.
10. Testar: deep-links das cinco abas, Voltar/Avançar, navegação por teclado, foco de diálogos, `Escape`, ícones informativos, botões de Selecionar/Simular, filtro de opcionais e persistência das seleções.
11. Executar cálculos e cenários da seção 5, além de valores desconhecidos para IA de mensagens, prevenção de duplicidade e limites de números para ligações. Testar sem envio real ou pagamento.
12. Verificar contraste, nomes de controles, idioma pt-BR, formatação de valores, títulos e hierarquia sem excesso de texto e ausência de indicadores enganosos como “mais vendido” sem base.

**Fase D — Entrega sob autorização do ambiente**

13. Publicar apenas na **demonstração ou Dev autorizado na sessão**. Não tocar produção, contratos, clientes, Meta, números comerciais, gateways ou VPS operacional sem escopo/permissão correspondente.
14. Registrar link da versão nova, commit/PR, data, ambiente, capturas desktop/mobile, checklist de testes, pendências de homologação, erros e plano de rollback. Verificar a URL depois do deploy; não chamar de “publicado” antes de retorno de sucesso.

## 9. Critérios objetivos de aceite

- [ ] Visual da Imagine fiel aos tokens `#F9941D`, `#171B19`, fundo claro e tipografia atual, sem tema azul nem caixas decorativas pesadas.
- [ ] Exatamente cinco abas, uma visível por vez; hashes e histórico funcionam inclusive no mobile.
- [ ] Três cartões exibem preços **499 / 999 / 1.490**, dois indicadores e **funcionalidades comercialmente relevantes** no próprio cartão.
- [ ] R$ 790 aparece **uma única vez sob os três planos**, e é detalhado separadamente apenas no Simulador.
- [ ] Campanhas, automações, chatbot, memória, agenda/contatos, tarefas, retornos e integrações não desaparecem da vitrine; satisfação aparece nos planos aplicáveis e com o estado correto.
- [ ] IA de texto redireciona ao Imagine Agentes de IA, sem cobrança duplicada nem preço local inventado.
- [ ] Opcionais aprovados mostram **590 / 190 / 290 / 89 / 490** com unidades corretas; API 10.000 envios por **sistema**.
- [ ] Itens ainda propostos permanecem identificados como sujeitos a validação; tarifas Meta à parte.
- [ ] Os cálculos das composições exemplificadas estão corretos, com primeiro ciclo, mensalidade e ativações separadas.
- [ ] A interface mobile funciona, é navegável por teclado e não tem scroll horizontal inesperado.
- [ ] Regras de campanha, saúde dos contatos e limite de pessoas não são apresentadas como implementadas sem validação no sistema real.
- [ ] Publicação apenas no ambiente autorizado, com evidências reais e opção de rollback.

## 10. Links e arquivos essenciais

- **Guia mestre (este documento):** `docs/whatsapp/Imagine-WhatsApp-Guia-Mestre-Implementacao-Work-v1.0.md` em `rafhael100/imagine-comercial`.
- **Referência visual v0.17:** https://github.com/rafhael100/imagine-comercial/blob/main/docs/whatsapp/Imagine-WhatsApp-Vitrine-Comercial-Work-v0.17.md
- **Prévia HTML v0.17:** `imagine_whatsapp_vitrine_v017_identidade_imagine.html`, Biblioteca Imagine / anexo a esta conversa.
- **Especificação comercial detalhada:** `Imagine-WhatsApp-Estrutura-Comercial-2026-12-23-v0.13.md`, Biblioteca.
- **Integrações e API:** `Imagine-WhatsApp-Integracoes-API-Work-v0.4.md`, Biblioteca.
- **Contratação central dos agentes:** `Imagine-Agentes-de-IA-Contratacao-Centralizada-Work-v0.1.md`, Biblioteca.
- **Saúde dos Contatos:** https://github.com/rafhael100/imagine-comercial/blob/main/docs/whatsapp/Imagine-WhatsApp-Protecao-de-Envios-e-Saude-dos-Contatos-Work-v1.0.md
- **Design system real:** https://github.com/rafhael100/imagine-portal/blob/main/portal.css
- **Site comercial atual de referência:** https://github.com/rafhael100/imagine-portal/blob/main/index.html
- **Demonstração existente:** https://imagine-whatsapp-demo-20261223.convivialbarge64.chatgpt.site

## 11. Texto curto para iniciar a tarefa no Work

> Atualize a vitrine comercial existente do Imagine WhatsApp com base no guia mestre v1.0 em `rafhael100/imagine-comercial/docs/whatsapp/Imagine-WhatsApp-Guia-Mestre-Implementacao-Work-v1.0.md`, na referência visual v0.17 e na prévia HTML correspondente. Localize a fonte real da demonstração hospedada antes de modificar código. Aplique identidade Imagine, mantenha cinco abas e mostre os recursos importantes em cada plano, sem repetir a implementação nos cartões. Preserve preços definidos, estados propostos, integração nativa gratuita, IA de mensagens central no Imagine Agentes, IA de voz no WhatsApp, API por sistema e regras de consumo. Atualize o projeto existente, não crie mais uma prévia isolada. Teste desktop/mobile, acessibilidade e simulação, publique somente no ambiente autorizado e entregue URL/commit/evidências/rollback. Não mexa em produção, pagamentos, números reais ou Meta sem autorização específica.

**Fim.**