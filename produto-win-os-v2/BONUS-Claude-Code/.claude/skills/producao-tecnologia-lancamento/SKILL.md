---
name: producao-tecnologia-lancamento
description: Prepara e acompanha a liberação de um produto para usuários — plano de beta, onboarding e material de uso, métricas de adoção, coleta de feedback e decisão do que vem depois do MVP. Habilidade acionada pela skill orquestradora producao-tecnologia-gerente. Use quando o pedido for sobre liberar o produto, beta testers, ensinar o usuário a usar, medir se o produto está sendo usado ou decidir os próximos passos com base no feedback — não usar para a divulgação/marketing do lançamento (isso é Marketing) nem para a venda do produto (isso é Comercial).
---

# Habilidade: Lançamento e Feedback

## Contexto obrigatório
Leia `/memoria/negocio.md`, `/memoria/tom-de-voz.md` e, em `/saidas/`, o PRD (critérios de sucesso) e o último parecer de qualidade do produto.

## O que pedir se não tiver
- Parecer de `producao-tecnologia-qualidade` liberando a versão.
- Quem serão os primeiros usuários (equipe interna, alguns clientes, todos).

## Procedimento
1. Defina o **tipo de liberação**: interna, beta com poucos usuários escolhidos, ou geral. Para MVP, preferir beta.
2. Prepare o **onboarding**: passo a passo de primeiro uso, em linguagem simples e no tom de voz da empresa (vídeo curto, tutorial ou mensagem de boas-vindas).
3. Defina as **métricas de acompanhamento** ligadas aos critérios de sucesso do PRD (quantos usam, com que frequência, onde desistem).
4. Monte o **canal de feedback**: como o usuário relata problema ou sugestão, e com que frequência isso é revisado.
5. Após o período combinado, consolide **uso + feedback** e recomende: seguir evoluindo, ajustar, ou encerrar o produto. As melhorias aprovadas voltam para `producao-tecnologia-escopo-mvp` / `producao-tecnologia-planejamento`.
6. Se o lançamento precisar de divulgação ou venda, sinalize ao Squad Coordenador para acionar Marketing ou Comercial.

## Entrega
Salvar em `/saidas/AAAA-MM-DD/producao-tecnologia/lancamento-<produto>.md`.

## Regras
- Nunca liberar acesso, enviar convite ou mensagem real a usuários sem aprovação explícita do CEO a cada vez.
- Não prometer funcionalidade futura ao usuário sem ela estar aprovada no roadmap.
