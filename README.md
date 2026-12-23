# Imagine Comercial

Site público comercial da Imagine Comunicação Digital — `imaginecomunicacao.com.br`.

**Decisão técnica aprovada (08/11/2026): Astro**, arquitetura **SEO-first** e **híbrida** (SSG como padrão; SSR controlado somente se necessário e após homologação). A prova de conceito comparativa com Next.js/Nuxt foi dispensada por decisão do responsável.

## Responsabilidades
- Páginas comerciais, conteúdo indexável, experiência de conversão e CTAs para o Portal Imagine.
- Core Web Vitals, acessibilidade, metadados, dados estruturados fidedignos, sitemap e URLs canônicas.
- Catálogo publicável e CMS **gerenciados pelo Portal**; o Portal é autoridade sobre identidade, contratos, preços oficiais, checkout, pagamentos e documentos fiscais.
- Imagine SEO Engine separado analisa, monitora e propõe otimizações; não é dependência de disponibilidade do site.

## Estado e segurança
Repositório inicializado documentalmente. **Sem site em produção, DNS modificado, integração real com Portal, SEO Engine, Search Console, pagamento, clientes, credenciais ou dados reais.**

Todo código funcional deve entrar por branch isolada e PR draft, com testes e revisão; sem merge/deploy automático. Não incluir dados pessoais, tokens ou chaves no repositório público.

Diretrizes transversais:
- https://github.com/rafhael100/imagine-portal/issues/99
- https://github.com/rafhael100/imagine-portal/issues/100
- https://github.com/rafhael100/imagine-portal/issues/102

## Definições de produtos — 23/12/2026

- [Índice de decisões e orientação ao Work](docs/README.md).
- [Imagine Social: planos, preços e operação autônoma](docs/social/Imagine-Social-Definicao-Comercial-v1.0.md).
- [LinkedIn e Perfil da Empresa no Google: orientação de implementação para o Work](docs/social/Imagine-Social-LinkedIn-Google-Implementacao-Work-v1.0.md).
- [Catálogo estruturado do Social](docs/social/Imagine-Social-Catalogo-v1.0.json).
- [Guia mestre para implementação futura pelo Work](docs/work/Imagine-Work-Guia-Mestre-v1.0.md).
- [Operador de Voz: especificação no projeto dos agentes](https://github.com/rafhael100/imagine-ai-agents/blob/main/docs/operador-de-voz/Imagine-Operador-de-Voz-Especificacao-Work-v1.0.md).

Os valores do Social estão documentados; os valores e franquias de voz permanecem pendentes. Esta publicação versiona documentação e não representa atualização do catálogo em produção ou implantação das funcionalidades.
