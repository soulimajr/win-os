---
name: producao-tecnologia-arquitetura
description: Escolhe a abordagem técnica de um produto — no-code/low-code vs. código, stack, banco de dados, integrações, hospedagem, segurança básica e custo mensal estimado de infraestrutura. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for sobre qual tecnologia usar, como os sistemas se conectam, quanto vai custar manter no ar, ou se dá pra fazer com ferramenta pronta — não usar para definir funcionalidades (isso é producao-tecnologia-escopo-mvp) nem para implementar (isso é producao-tecnologia-desenvolvimento).
---

# Habilidade: Arquitetura e Stack

## Contexto obrigatório
Leia `/producao-tecnologia/contexto.md` (ferramentas e stack que a empresa já usa) e o PRD do MVP em `/saidas/`, se existir.

## O que pedir se não tiver
- O escopo do MVP aprovado. Sem ele, qualquer escolha de stack é prematura.
- Quem vai construir e manter (equipe própria, freelancer, a própria IA com revisão do CEO) e o nível técnico dessa pessoa.
- Limite de custo mensal aceitável para manter o produto no ar.

## Procedimento
1. Avalie primeiro se o MVP pode ser feito com **ferramenta pronta ou no-code** (planilha + automação, formulário, ferramenta SaaS existente). Se puder, recomende isso como primeira opção — mais barato e mais rápido de testar.
2. Se precisar de código, proponha a **stack mais simples** que resolve: preferir o que a empresa já usa e o que quem vai manter conhece.
3. Liste as **integrações** necessárias (WhatsApp, Meta, Google, pagamento, CRM etc.) e o que cada uma exige (conta, API, aprovação).
4. Defina onde os **dados** ficam e o cuidado mínimo de segurança e privacidade (LGPD, senhas, quem acessa o quê).
5. Estime o **custo mensal** de infraestrutura e ferramentas para o MVP e para um cenário com mais usuários.
6. Apresente no máximo **2 ou 3 opções** com prós, contras e custo — e uma recomendação.

## Entrega
Salvar em `/saidas/AAAA-MM-DD/producao-tecnologia/arquitetura-<produto>.md`.

## Regras
- Nunca contratar serviço, criar conta paga ou gerar chave de API sem aprovação explícita do CEO.
- Não escolher tecnologia por moda — justificar pela necessidade do MVP e pela capacidade de manutenção.
- Não pedir nem registrar senhas e chaves em arquivos desta pasta.
