---
name: producao-tecnologia-qualidade
description: Garante a qualidade de um produto antes de liberar — testa contra os critérios de aceite, roda um checklist de liberação (funcionamento, celular, segurança, dados), registra bugs com prioridade e dá o parecer de liberar ou não. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for testar, revisar, "está pronto pra liberar?", listar bugs ou validar uma entrega do desenvolvimento — não usar para corrigir os bugs (isso é producao-tecnologia-desenvolvimento).
---

# Habilidade: Qualidade e Testes

## Contexto obrigatório
Leia, em `/saidas/`, o PRD (critérios de aceite) e o resumo da entrega que está sendo testada.

## O que pedir se não tiver
- Acesso a uma versão de teste do produto (nunca testar alterando dados reais de clientes).
- Os critérios de aceite da funcionalidade.

## Procedimento
1. Teste cada **critério de aceite** da entrega e marque: passou / falhou / não deu para testar.
2. Teste o **caminho errado**: campos vazios, dados inválidos, clique duplo, internet lenta, usuário sem permissão.
3. Rode o **checklist de liberação**:
   - Funciona no celular (o público usa principalmente o celular)
   - Textos claros e sem termo técnico para o usuário final
   - Nenhuma senha, chave ou dado pessoal exposto
   - Dados salvos corretamente e sem perder informação
   - Mensagens de erro compreensíveis
4. Registre cada **bug** com: o que aconteceu, passo a passo para repetir, o que deveria acontecer e prioridade (bloqueia / importante / pode esperar).
5. Dê o **parecer**: liberar, liberar com ressalvas (listar) ou não liberar.

## Entrega
Salvar em `/saidas/AAAA-MM-DD/producao-tecnologia/qa-<produto>-<entrega>.md`.

## Regras
- Bug que bloqueia impede o parecer "liberar", mesmo com pressão de prazo — a decisão de liberar assim mesmo é do CEO.
- Não corrigir o bug aqui — devolver para `producao-tecnologia-desenvolvimento`.
