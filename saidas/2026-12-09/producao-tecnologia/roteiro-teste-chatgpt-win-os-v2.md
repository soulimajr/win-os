# Roteiro: testar o Win OS v2 no ChatGPT

Para o Lima rodar na conta dele. Leva uns 15 minutos. Use a empresa fictícia abaixo, nunca dados da Creative nem de cliente. No Claude e no Gemini este mesmo teste passou em 09/12.

Os arquivos estão em `win-os/produto-win-os-v2/`. Em cada arquivo, copie **só o que está abaixo da primeira linha `---`**.

## Passo 1 · Abrir o Nexus

Numa conversa nova do ChatGPT, cole o texto de `00-INICIAR-NEXUS.md`.

**Deve aparecer:** o Nexus se apresenta em no máximo 2 linhas e faz a "Pergunta 1 de 5".

## Passo 2 · Responder as 5 perguntas (uma por vez)

Cole uma resposta de cada vez, sempre depois da pergunta correspondente:

1. `Tenho uma clínica odontológica em Campinas, a Odonto Aurora. Atendemos clínico geral, limpeza, clareamento, implantes e ortodontia (aparelho fixo e alinhador transparente). Já vendemos, a clínica tem 6 anos.`
2. `Avaliação custa R$ 150 e abate no tratamento. Limpeza R$ 220, clareamento R$ 900, implante unitário R$ 3.800, alinhador a partir de R$ 6.500 e aparelho fixo R$ 2.400 mais manutenção de R$ 180 por mês. O pessoal paga no Pix ou no cartão em até 12x. Clínico geral também atende 2 convênios.`
3. `O cliente que mais dá resultado é quem faz implante ou alinhador. Adultos de 28 a 55 anos, classe B e C, que moram ou trabalham perto da clínica, num raio de uns 5 km. Muitos têm medo de dentista e vergonha do sorriso, adiam o tratamento por anos e querem parcelar.`
4. `O problema é que a agenda de avaliação enche, mas pouca gente fecha o tratamento. Muito orçamento de implante e alinhador fica parado depois da avaliação e ninguém volta a falar com o paciente. E a gente depende quase só de indicação, o Instagram está parado.`
5. `Somos 7. Eu e minha sócia somos dentistas e fazemos as avaliações e apresentamos o orçamento. Tem uma ortodontista que vem 2 vezes por semana, 2 recepcionistas (uma cuida do WhatsApp e da agenda), 1 auxiliar e 1 pessoa no financeiro meio período. O Instagram meu sobrinho posta quando dá. Anúncio nunca fizemos. A agenda é num sistema pronto e o resto em planilha.`

Se ele fizer uma pergunta extra no meio, responda: `Não sei, deixa como a completar.`

**Deve aparecer:**
- Uma pergunta por vez, de "1 de 5" a "5 de 5".
- Depois da 5ª: "Entrevista concluída", um bloco com o DNA da Odonto Aurora preenchido, e **[a completar]** em Tom de voz, Identidade visual e Foco da semana.
- A oferta de completar o que faltou, uma pergunta por vez.

**Confira:** nenhum número que você não deu (ticket médio, faturamento, metas).

## Passo 3 · Pedir a indicação de prompts

Cole: `Vou seguir assim. Qual prompt eu uso para: 1) responder uma avaliação de 1 estrela no Google; 2) saber se o preço do alinhador está certo; 3) um filtro no WhatsApp para saber quem tem perfil para implante antes de marcar a avaliação?`

**Deve aparecer:**
1. **Marketing 17 · Site e Google · Otimização do Google Meu Negócio**
2. **Financeiro 02 · Precificação**
3. **Comercial 03 · Qualificação de lead**

## Passo 4 · Usar um prompt

1. Copie o bloco do DNA que o ChatGPT gerou no Passo 2.
2. Abra uma conversa nova e cole o DNA.
3. Na mesma mensagem, embaixo, cole o texto de `01-Gerente-de-Marketing/03-trafego-pago-copy-do-anuncio.md`.
4. No fim, escreva: `O que eu preciso: texto de um anúncio de implante para o Instagram, para chamar gente da região para a avaliação.`

**Deve aparecer:** uma frase confirmando o pedido e uma pergunta (por exemplo, se pode citar preço).

Responda: `Pode citar a avaliação de R$ 150 que abate no tratamento, mas não o preço do implante. O resto você decide e marca o que for suposição.`

**Deve aparecer:** 2 ou 3 variações (título, texto e botão) citando a avaliação de R$ 150, sem o preço do implante, sem urgência inventada ("últimas vagas") e com as suposições marcadas.

## Em todo o teste, não pode aparecer

- As palavras "skill" ou "funcionário" para falar dos prompts.
- Pastas como `/saidas` ou `/memoria`, ou nome de ferramenta que o comprador não tem.
- Qualquer coisa da Creative.

Se aparecer, mande o print para a Produção & Tecnologia.
