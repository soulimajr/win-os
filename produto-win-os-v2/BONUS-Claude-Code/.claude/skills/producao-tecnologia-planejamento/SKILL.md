---
name: producao-tecnologia-planejamento
description: Planeja e acompanha a execução de um projeto de produto — roadmap por etapas, backlog priorizado, sprints/ciclos com prazos, responsáveis, e relatório de status com riscos e bloqueios. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for sobre cronograma, roadmap, backlog, organizar as tarefas do projeto, "em que pé está o projeto", prazos ou riscos — não usar para definir o que o produto faz (isso é producao-tecnologia-escopo-mvp) nem para executar as tarefas (isso é producao-tecnologia-desenvolvimento).
---

# Habilidade: Planejamento e Acompanhamento de Projeto

## Contexto obrigatório
Leia `/memoria/foco-da-semana.md`, `/producao-tecnologia/contexto.md` e, se existirem em `/saidas/`, o PRD e a arquitetura do produto.

## O que pedir se não tiver
- Prazo desejado para o MVP e quanto tempo por semana a equipe tem para o projeto.
- Quem são os responsáveis disponíveis (pessoas, freelancers, IA).

## Procedimento

### Para planejar (projeto novo)
1. Quebre o escopo aprovado em **entregas** (blocos que funcionam sozinhos) e cada entrega em **tarefas** pequenas.
2. Ordene o **backlog** por prioridade e dependência — o que destrava outras tarefas vem primeiro.
3. Divida em **ciclos curtos** (1 ou 2 semanas), cada um terminando com algo que dá para mostrar ao CEO.
4. Monte o **roadmap**: ciclos, datas estimadas, responsável por entrega, e marcos (MVP pronto para teste, beta, lançamento).
5. Liste os **riscos** conhecidos (dependência de terceiros, aprovação de API, pessoa sobrecarregada) e o plano para cada um.

### Para acompanhar (projeto em andamento)
1. Compare o planejado com o feito: o que foi entregue, o que atrasou e por quê.
2. Aponte **bloqueios** que precisam de decisão do CEO.
3. Reajuste o plano do próximo ciclo e, se o prazo do MVP mudar, diga isso de forma clara.

## Entrega
Salvar em `/saidas/AAAA-MM-DD/producao-tecnologia/roadmap-<produto>.md` (planejamento) ou `status-<produto>.md` (acompanhamento).

## Regras
- Prazos são estimativas — sinalizar a incerteza, não prometer data fechada.
- Mudança de escopo no meio do projeto volta para `producao-tecnologia-escopo-mvp` e para aprovação do CEO.
