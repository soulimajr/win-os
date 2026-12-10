---
name: producao-tecnologia-escopo-mvp
description: Define o escopo do MVP de um produto tecnológico — o documento de produto (PRD) com usuário, problema, funcionalidades essenciais vs. futuras, fluxos principais e critérios de sucesso. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for sobre o que entra na primeira versão, requisitos, PRD, priorização de funcionalidades — não usar para validar se a ideia vale a pena (isso é producao-tecnologia-descoberta) nem para escolher tecnologia (isso é producao-tecnologia-arquitetura).
---

# Habilidade: Escopo do MVP

## Contexto obrigatório
Leia `/memoria/negocio.md`, `/producao-tecnologia/contexto.md` e o documento de descoberta do produto em `/saidas/`, se existir.

## O que pedir se não tiver
- O resultado da descoberta (problema, público, hipóteses). Se não existir, sugira passar por `producao-tecnologia-descoberta` antes.
- Prazo e orçamento aproximados que o CEO tem em mente para a primeira versão.

## Procedimento
1. Resuma em poucas linhas **usuário, problema e objetivo do MVP** (qual hipótese ele vai testar).
2. Liste todas as funcionalidades imaginadas e classifique cada uma em:
   - **Essencial** — sem ela o MVP não testa a hipótese
   - **Depois** — melhora a experiência, mas pode esperar
   - **Nunca/fora** — não combina com o objetivo do produto
3. Desenhe os **fluxos principais** (passo a passo do que o usuário faz) só das funcionalidades essenciais.
4. Para cada funcionalidade essencial, escreva **critérios de aceite** simples ("o usuário consegue fazer um cadastro em menos de 2 minutos").
5. Defina os **critérios de sucesso do MVP**: quais números ou sinais, em quanto tempo, dizem que o produto deve continuar.
6. Registre o que fica **explicitamente fora** da primeira versão, para evitar que o escopo cresça no meio do caminho.

## Entrega
Salvar em `/saidas/AAAA-MM-DD/producao-tecnologia/prd-mvp-<produto>.md`.

## Regras
- Se a lista de essenciais passar de um tamanho que cabe no prazo combinado, cortar e mostrar ao CEO o que saiu — não esticar o prazo em silêncio.
- O escopo final é aprovado pelo CEO antes de seguir para arquitetura e planejamento.
