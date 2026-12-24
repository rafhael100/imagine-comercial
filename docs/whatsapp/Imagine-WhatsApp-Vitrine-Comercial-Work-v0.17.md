# Imagine WhatsApp — Revisão visual fiel à identidade Imagine (v0.17)

**Data:** 23/12/2026 · **Destino:** Work / Imagine Comercial / Imagine WhatsApp · **Estado:** prévia navegável e especificação de UX, **não implantadas na demonstração hospedada nem na VPS Dev/produção**.

## 1. Motivo da revisão

O responsável rejeitou a evolução visual das prévias v0.14–v0.16. Problemas observados: descaracterização da identidade usada pelas demais páginas Imagine, excesso de caixas e textos que competiam com os preços, e retirada das funcionalidades que dão valor aos planos. **Não copiar o tema azul-escuro usado na v0.16 e não esconder os benefícios essenciais em outra aba.**

Esta versão retoma as referências verificadas no código do Imagine Portal (`rafhael100/imagine-portal`, `portal.css` e `index.html`):

- Laranja institucional **#F9941D**; texto quase preto **#171B19**; cinzas neutros; fundo branco com seções cinza muito claro.
- Tipografia **Manrope nos títulos/preços** e **DM Sans nos textos** (com fallbacks do sistema quando fontes remotas indisponíveis).
- Layout arejado com limites finos, botões sólidos escuros e destaque laranja econômico; sem fundos azulados, cartões excessivamente estilizados, gradientes ou decoração concorrendo com o preço.
- Identificação Imagine consistente com a vitrine anterior, respeitando a hierarquia e sem apresentar logotipo não homologado como arquivo oficial.

## 2. Estrutura preservada — cinco abas

Manter **Planos**, **Adicionais**, **Simulador**, **Integrações**, **Guia e dúvidas**; **uma aba visível por vez**. Navegação por hashes `#planos`, `#adicionais`, `#simulador`, `#integracoes` e `#guia`, responsiva e acionável por teclado. Os CTAs de plano/extra selecionam a composição e abrem o simulador, sem checkout real.

## 3. Cartões de planos — informações que não podem desaparecer

A apresentação principal deve ser comercial e legível, mas listar no próprio cartão cada área de benefício incluída — com indicadores objetivos, sem parágrafos longos. Iniciar por nome do plano e preço, depois dois indicadores de capacidade, depois a seção **O que está incluído**:

| Recurso visível | Essencial | Profissional | Escala |
|---|---:|---:|---:|
| Mensalidade | **R$ 499** | **R$ 999** | **R$ 1.490** |
| Usuários e departamentos | 3 / 2 | 8 / 5 | 20 / 10 |
| Pessoas com mensagens no mês | 500 | 2.000 | 7.500 |
| Cadastros na agenda | 5.000 | 20.000 | 100.000 |
| **Central de atendimento em equipe** | Incluída | Incluída | Incluída |
| **Agenda de contatos e tarefas** | Incluídas na proposta | Incluídas na proposta | Incluídas na proposta |
| **Chatbot visual** | 3 fluxos | 15 fluxos | 50 fluxos |
| **Memória de respostas automáticas** | 100 | 500 | 2.000 |
| **Automações/mês** | 1.000 | 5.000 | 20.000 |
| **Campanhas simultâneas** | 1 | 3 | 10 |
| **Agendamentos de mensagens e retornos** | Propostos | Propostos | Propostos |
| **Pesquisa de satisfação** | Não prevista | Proposta | Proposta |
| **Distribuição automática** | Não prevista | Proposta | Proposta |
| **Integrações nativas com a Imagine** | Sem taxa de conexão | Sem taxa de conexão | Sem taxa de conexão |

**Regras de layout:** limitar a uma única linha curta por benefício (oito a nove bullets por cartão), com palavras-chave em negrito. **Preço do plano é o primeiro destaque visual**, não competindo com textos de explicação. Os dois limites (pessoas/mês e cadastros na agenda) ficam em duas colunas simples, não em caixas coloridas. O ícone `i` abre exemplos e regras de contagem. A expansão de comparação técnica fica fechada por padrão, **sem substituir as funcionalidades visíveis nos cartões**.

**Implementação:** em uma única nota depois dos três cartões: `* Implementação única de R$ 790, cobrada à parte da mensalidade. Tarifas Meta não incluídas.` Não repetir R$ 790 em cada plano.

## 4. Vender opcionais sem confundi-los com benefícios incluídos

Na aba **Adicionais**, destacar com preço, descrição de uma frase e detalhe sob demanda:

- **IA para responder mensagens:** opcional contratado no **Imagine Agentes de IA**, valores e franquias desse catálogo; integração nativa gratuita e sem cobrança de agente em duplicidade.
- **IA atendendo ligações recebidas no WhatsApp:** módulo Operador de Voz, entrada **R$ 590/mês**, ativação e franquia ainda propostas; não prometer telefonia convencional.
- **Ligações com a equipe:** **R$ 190/mês por número habilitado**.
- **Número WhatsApp adicional:** **R$ 290/mês por número**.
- **Transcrição de áudios:** **R$ 89/mês**.
- **API para sistema próprio:** **R$ 490/mês por sistema, com até 10.000 envios próprios por mês para cada sistema**.
- Outros opcionais de capacidade seguem na categoria Mais capacidade, com valores em avaliação quando aplicável: usuário adicional, pacote de cinco usuários, +1.000 pessoas com mensagens/mês, +10.000 cadastros, fluxos, automações, memória local, armazenamento, retenção ampliada e acompanhamento de configuração.

O **chatbot por regras e a memória local automática** são benefícios incluídos e NÃO exigem compra de agente generativo. Não inferir que o valor da IA de texto seria R$ 0 por ainda não haver preço no catálogo central. Não embutir custos da Meta, nem alterar contratos atuais.

## 5. Simulador e interações

Separar mensalidade, implantação única e ativações específicas. Adicionais escolhidos devem aparecer no resumo; contratos de IA de mensagens têm valor a consultar e o total será **parcial**, jamais preço definitivo. Retentativas de interação e troca de abas não devem apagar escolhas. Respeitar limite de números: não simular chamadas da equipe em mais números do que os habilitados no WhatsApp; quando necessário, ajustar e avisar.

## 6. Prévia e testes locais

Arquivo HTML autônomo: `imagine_whatsapp_vitrine_v017_identidade_imagine.html`, salvo na Biblioteca. Cinco abas, três cartões, oito a nove funcionalidades visíveis por plano. **Testado localmente** com navegador automatizado em desktop (1440 px) e celular (390 px): seleção de plano, ajuda de capacidade, troca de abas, adicional de Voz (R$ 590), API (R$ 490), cálculo de primeira cobrança, quantidade de números para ligações e ausência de rolagem horizontal no celular. A renderização de testes utilizou fallbacks locais de tipografia quando o ambiente de homologação não carregava fontes externas. Esses testes não homologam produção.

## 7. Próxima atuação do Work

1. Identificar código e estilos da versão ativa da demonstração hospedada e seu contexto de implantação.
2. Aplicar a revisão mantendo a identidade visual usada pelos demais produtos, preferindo classes/tokens já existentes no projeto, sem copiar o HTML inteiro cegamente para outra base.
3. Conferir feature gates, benefícios efetivamente liberados e estados propostos. Não anunciar funcionalidades como operacionais sem homologação.
4. Revalidar desktop e celular, tabulação, idioma português, acessibilidade, trocas de planos, adicionais e calculadora.
5. Publicar **somente no ambiente autorizado**, registrar URL, versão, testes e reversão; não alterar a VPS/produtos operacionais por causa desta prévia.

**Nota de escopo:** esta versão corrige a experiência comercial e não autoriza novas cobranças, envios, migrações nem integrações reais.