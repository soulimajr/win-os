# Guia de instalação do Win OS

O Win OS é uma pasta de textos. Você não instala nada no computador: a instalação acontece dentro da sua IA (ChatGPT, Claude ou Gemini), em três passos.

## O que tem na pasta

| Arquivo ou pasta | Para que serve |
|---|---|
| `00-INICIAR-NEXUS.md` | O Nexus: entrevista você e monta o DNA da empresa. Cole primeiro. |
| `00-CONTEXTO-DO-NEGOCIO.md` | Modelo do DNA. Depois da entrevista, salve aqui o texto que o Nexus gerar. |
| `01-Gerente-de-Marketing` | 23 prompts: tráfego pago, redes sociais, site, Google Meu Negócio, vídeo e criativos |
| `02-Gerente-Comercial` | 7 prompts: prospecção, qualificação, proposta, onboarding e retenção de clientes |
| `03-Gerente-Financeiro` | 5 prompts: fluxo de caixa, precificação, relatório financeiro e cobrança |
| `04-Gerente-de-Administracao` | 5 prompts: documentos e contratos, processos, comunicação interna e eventos |
| `05-Gerente-de-Producao-e-Tecnologia` | 8 prompts: da ideia de um produto digital ao lançamento |
| `BONUS-Claude-Code` | Para quem usa o Claude Code: as mesmas habilidades em formato de skill. Opcional. |

São **5 gerentes e 48 prompts**. Em cada pasta, o arquivo `00` é o gerente: ele organiza o pedido e diz qual prompt usar. Os outros arquivos são os especialistas de cada tarefa.

---

## Passo 1 · Ative o Nexus (30 segundos)

**Jeito manual (funciona em qualquer IA, gratuita ou paga):**
1. Descompacte a pasta do Win OS no computador.
2. Abra o arquivo `00-INICIAR-NEXUS.md` (pode ser no Bloco de Notas).
3. Copie todo o texto abaixo da linha.
4. Abra uma conversa nova no ChatGPT, no Claude ou no Gemini, cole e envie.

**Jeito automático (se a sua IA aceita arquivos .zip, como o ChatGPT pago):**
1. Arraste o arquivo `.zip` do Win OS para a conversa.
2. Envie esta mensagem:

```
Extraia o arquivo ZIP que enviei, leia o arquivo 00-INICIAR-NEXUS.md e siga as instruções dele comigo, começando pela pergunta 1.
```

## Passo 2 · Responda às 5 perguntas

O Nexus pergunta o que você vende, quanto custa, quem é o seu cliente ideal, o que trava o negócio e como é a sua equipe. Uma pergunta por vez. Responda com calma: quanto mais concreto, melhor o resultado de todos os prompts.

No fim, ele gera o **DNA do Negócio**. Copie esse texto e salve no arquivo `00-CONTEXTO-DO-NEGOCIO.md` (ou numa nota). Onde aparecer **[a completar]**, você pode completar na hora com o Nexus ou deixar para depois: os gerentes perguntam quando precisarem.

## Passo 3 · Use os gerentes no dia a dia

1. Abra a conversa onde está o seu DNA (ou cole o DNA numa conversa nova).
2. Abra a pasta do gerente da área e escolha o prompt da tarefa. Se não souber qual é, use o `00` do gerente, ou pergunte ao Nexus.
3. Copie o texto abaixo da linha do prompt, cole na conversa e diga o que precisa.
4. A IA faz perguntas e entrega o rascunho. Você revisa e decide: nada é publicado, enviado ou cobrado sem você.

Quando um prompt mandar usar outro (ex.: a proposta depois da qualificação), ele diz o nome. É só abrir esse arquivo e colar na mesma conversa.

---

## Dica: salve o DNA uma vez e pare de colar

Em vez de colar o DNA toda vez, deixe ele salvo na IA:

- **ChatGPT:** crie um Projeto e cole o DNA nas instruções do projeto. Toda conversa dentro dele já conhece a sua empresa.
- **Claude:** crie um Projeto e coloque o DNA no conhecimento do projeto.
- **Gemini:** crie um Gem e cole o DNA nas instruções dele.

Depois disso, basta abrir uma conversa dentro do Projeto ou do Gem e colar o prompt da tarefa.

## Dica: receba o rascunho mais rápido

Responda só o que souber. O resto a IA assume e marca como suposição. Assim a primeira entrega chega logo, sem esperar uma pergunta atrás da outra, e você só corrige o que estiver errado.

Quando a IA perguntar algo que você não sabe, responda:

```
O resto você assume e marca como suposição.
```

## Mantenha o DNA atualizado

- Toda semana, atualize a seção **Foco da semana**: é ela que diz aos gerentes o que priorizar.
- Mudou preço, produto, público ou equipe? Atualize o DNA e salve de novo no Projeto ou no Gem.

## Bônus para quem usa o Claude Code

A pasta `BONUS-Claude-Code` traz as mesmas 48 habilidades no formato de skill do Claude Code, com o coordenador e os modelos de contexto. Ela é opcional: quem usa só o ChatGPT, o Claude ou o Gemini no navegador não precisa dela. As instruções estão em `BONUS-Claude-Code/LEIA-ME-BONUS.md`.
