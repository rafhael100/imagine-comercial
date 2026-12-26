# Imagine WhatsApp v0.19 no Comercial Dev

[Tarefa #837](https://github.com/rafhael100/imagine-comercial/issues/837) · [Handoff v1.1](../../../docs/whatsapp/Imagine-WhatsApp-Pagina-Unica-Handoff-Work-v1.1.md) · [Rota de homologação](https://comercial-dev.imaginecomunica.com.br/servicos/imagine-whatsapp/)

## Diagnóstico de 26/12/2026

O Dev serve a vitrine com site81, product81 e basepage89 da Conta. A página anterior mostrava uma oferta de R$ 199,00 com formulário de pedido, sem o simulador atualizado. Social, Performance e CRM já têm extensões no mesmo serviço. A decisão de página contínua substitui as abas antigas. A referência visual foi Imagine_WhatsApp_Pagina_Comercial_Unica_v019.html. Conferimos também o guia mestre v1.0, a vitrine v0.17, a estrutura v0.13 e a especificação de Saúde dos Contatos.

## Integração

- integrate.py acrescenta uma condição exclusiva da chave whatsapp em Dev. Mantém o cabeçalho, os links do Portal, os estilos comuns, o nonce, o rodapé, o carrinho e o Faísca. O guia da própria rota recebe as condições comerciais novas. O acesso a pedidos anteriores continua pelo Portal.
- layout.py e view.py compõem o conteúdo do produto e usam os links reais de Agentes e CRM. central.html é apenas a ilustração estática da central, adaptada da prévia. whatsapp.css fica limitado ao produto.
- catalog.json guarda preços em centavos e distingue propostas. whatsapp.js opera no navegador e só copia o resumo por comando do visitante. O simulador não envia seleções ao checkout anterior. Nenhuma mudança em contratos, pedidos, catálogo de faturamento, números, campanhas ou credenciais.
- A homologação da vitrine não atesta a operação de voz, envio, chatbot, retenção, integrações nem Saúde dos Contatos. Franquias em avaliação e serviços pontuais ficam fora dos valores conhecidos.

## Resultado da publicação em 26/12/2026

A [revisão 76c81c1](https://github.com/rafhael100/imagine-comercial/commit/76c81c1bf807650ba36f0aaad6adf27d0de74cd2) foi instalada na [vitrine de homologação](https://comercial-dev.imaginecomunica.com.br/servicos/imagine-whatsapp/). O instalador conferiu a cópia de segurança antes da troca. O serviço ficou ativo. A segunda verificação confirmou a versão instalada sem reaplicar alterações. As rotas HTTPS do WhatsApp, CRM, Social e Performance passaram nas duas verificações.

O comando `python3 -IB qa.py 76c81c1bf807650ba36f0aaad6adf27d0de74cd2 live` obteve a página publicada por HTTPS e testou essa resposta em Chromium com as demais requisições bloqueadas.

| Verificação após a instalação | Resultado |
| --- | --- |
| Preços, composição e integração | 14 simulações, 6 regras de separação de valores e 3 testes Python passaram |
| 1440, 1365, 768, 390, 375 e 320 px | Passaram as oito âncoras, explicações, comparação com 15 linhas, perguntas frequentes e simulador. O documento permaneceu sem rolagem horizontal |
| Navegador conectado diretamente ao Dev | Banner e central ilustrativa, três planos, explicação de pessoas por ciclo e atalho do Profissional conferidos. A largura do conteúdo coincidiu com os 1348 px disponíveis |
| Profissional, voz IA e uma API | R$ 999 + R$ 590 + R$ 490 = R$ 2.079 mensais. Com a implementação de R$ 790, o primeiro ciclo conhecido foi R$ 2.869. Ativação de voz, itens pendentes e tarifas da Meta ficaram à parte |
| Restaurar simulação | Voltou a R$ 999 mensais e R$ 1.789 no primeiro ciclo. Nenhum pedido foi enviado |

## Evidências antes da instalação

Na revisão 0721272, a resposta pública anterior foi usada como base para inserir o componente em memória e testar o resultado no Chromium. O ensaio preservou a navegação, os estilos, o JavaScript, o Faísca e a chamada final da resposta anterior. A validação após a instalação usou a resposta publicada sem montagem.

| Verificação | Resultado do ensaio |
| --- | --- |
| 1440, 1365, 768, 390, 375 e 320 px | Passou nas seis larguras, inclusive com tabela e perguntas abertas, sem rolagem horizontal do documento |
| Âncoras e explicações | Oito destinos, 27 explicações na largura de 1365, Enter, Escape e retorno do foco |
| Simulador | Troca de plano, preservação e remoção de adicionais, restauração, limites por número, ativações opcionais, resumo copiável e nenhuma requisição de operação |
| Profissional | R$ 999 mensais e R$ 1.789 no primeiro ciclo |
| Essencial com uma API | R$ 989 mensais e R$ 1.779 no primeiro ciclo |
| Profissional com voz | R$ 1.589 mensais e R$ 2.379 no primeiro ciclo, sem ativação proposta |
| Profissional com voz e uma API | R$ 2.079 mensais e R$ 2.869 no primeiro ciclo, sem ativação proposta |

## Reprodução e reversão

Na pasta da revisão rode `sha256sum -c SHA256SUMS`, `node --check whatsapp.js`, `node test_costs.cjs` e `python3 -B -m unittest`. Os testes do instalador simulam conflito, troca e restauração por falha de saúde.

Em pasta temporária exclusiva e sem privilégios, use Node 22, playwright-core 1.55.0, Chromium 140 e a cópia conferida de qa.py. A variável CHROMIUM aceita um executável local. Na VPS de teste foi usado @sparticuz/chromium 140.0.0 com NSS e NSPR extraídos em deps, sem instalação no serviço. Execute `python3 -IB qa.py COMMIT` para ensaiar e `python3 -IB qa.py COMMIT live` para exigir a versão efetivamente publicada. O Chromium recebe o HTML via interceptação local, sem envio de formulário nem conexões de negócio. As capturas de início por largura ficam nessa pasta.

A implantação é manual e exclusiva do Dev. Conferir o hash de release.py no diretório privado da operação. O instalador verifica os sete componentes contra hashes fixos, a versão dos Agentes, o ambiente e as travas. Use `python3 -IB release.py plan` antes de `apply`. O backup exclusivo é whatsapp837-v019.before. A troca reinicia só a Conta Dev e pode expirar sessões. O instalador reverte se a saúde ou a verificação HTTPS falhar após a substituição. Rode `verify` e repita os testes com a opção live. A ação `back` recompõe a versão anterior apenas se nenhum outro código tiver substituído essa revisão. Não force a reversão sobre alterações de terceiros.
