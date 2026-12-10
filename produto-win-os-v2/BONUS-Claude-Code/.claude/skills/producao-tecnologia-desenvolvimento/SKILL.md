---
name: producao-tecnologia-desenvolvimento
description: Constrói as funcionalidades de um produto tecnológico — código, telas, automações e integrações — seguindo o escopo, a arquitetura e o roadmap aprovados, em entregas pequenas e revisáveis. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for implementar, programar, montar uma automação, corrigir um bug já identificado ou construir uma tela — não usar para decidir o que construir (isso é producao-tecnologia-escopo-mvp) nem para testar antes de liberar (isso é producao-tecnologia-qualidade).
---

# Habilidade: Desenvolvimento

## Contexto obrigatório
Leia `/producao-tecnologia/contexto.md` e, em `/saidas/`, o PRD, a arquitetura e o roadmap do produto.

## O que pedir se não tiver
- Qual tarefa do roadmap está sendo feita e seus critérios de aceite.
- Onde fica o código/projeto (repositório próprio, ferramenta no-code) — produtos que vivem fora desta pasta são construídos no repositório deles, não aqui.

## Procedimento
1. Releia os **critérios de aceite** da tarefa antes de começar. Se estiverem vagos, pergunte — não interprete.
2. Trabalhe em **entregas pequenas**: uma funcionalidade ou correção por vez, que dê para revisar e testar sozinha.
3. Siga a **stack e os padrões** definidos na arquitetura; não introduza ferramenta ou biblioteca nova sem justificar.
4. Ao terminar, descreva em linguagem simples **o que foi feito, como testar e o que ficou pendente**.
5. Encaminhe para `producao-tecnologia-qualidade` antes de qualquer liberação.

## Entrega
O código/automação fica no local do projeto. O resumo de cada entrega vai para `/saidas/AAAA-MM-DD/producao-tecnologia/entrega-<produto>-<funcionalidade>.md`.

## Regras
- Nunca fazer deploy, publicar, commit/push ou liberar para usuários reais sem o CEO pedir explicitamente a cada vez.
- Nunca colocar senha, token ou chave de API dentro do código ou de arquivos desta pasta.
- Não ampliar o escopo da tarefa por conta própria — melhorias percebidas viram sugestão para o backlog.
