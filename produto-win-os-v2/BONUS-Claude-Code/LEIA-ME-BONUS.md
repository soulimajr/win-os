# Bônus: o Win OS no Claude Code

Esta pasta é para quem usa o **Claude Code** (o Claude que trabalha direto em pastas do computador). Ela traz as mesmas 48 habilidades dos prompts de copiar e colar, no formato de skill: o Claude lê os arquivos da sua empresa sozinho, escolhe a skill certa e salva o que produzir em pastas organizadas por data.

Se você usa o ChatGPT, o Claude ou o Gemini pelo navegador ou pelo aplicativo, não precisa desta pasta: use os prompts das pastas `01` a `05`.

## O que tem aqui

| Pasta ou arquivo | O que é |
|---|---|
| `CLAUDE.md` | Diz ao Claude Code para agir como o Nexus ao abrir a pasta |
| `coordenador/` | O papel do Nexus e o organograma completo |
| `.claude/skills/` | As 48 skills: 5 gerentes, 5 coordenações de área e 38 especialistas |
| `memoria/` | Modelos do negócio, do tom de voz e do foco da semana |
| `identidade/` | Modelo da identidade visual |
| `marketing/`, `comercial/`, `financeiro/`, `administracao/`, `producao-tecnologia/` | Modelo do contexto de cada setor |

A pasta `.claude` começa com ponto e pode ficar oculta no seu computador. No Windows, ative "Itens ocultos" na aba Exibir do Explorador de Arquivos; no Mac, aperte Cmd + Shift + ponto no Finder.

## Como instalar

1. Copie a pasta `BONUS-Claude-Code` para onde quiser no computador e, se preferir, renomeie (ex.: `win-os`).
2. Abra essa pasta no Claude Code.
3. Escreva: `Nexus, vamos começar.`
4. O Nexus faz a entrevista de entrada, uma pergunta por vez, e cria sozinho os arquivos `memoria/negocio.md`, `memoria/tom-de-voz.md`, `identidade/visual.md`, `memoria/foco-da-semana.md` e o `contexto.md` de cada setor que você for usar, a partir dos modelos `.example.md`.

## Como usar no dia a dia

- Peça direto ao Nexus (ex.: "Nexus, preciso de uma proposta para um cliente novo"). Ele identifica o setor e aciona o Gerente certo, que chama a skill da tarefa.
- Tudo o que for produzido fica em `saidas/AAAA-MM-DD/<setor>/`.
- Toda semana, atualize `memoria/foco-da-semana.md` (ou peça ao Nexus para atualizar com você).
- As skills só rascunham e recomendam: nada é publicado, enviado, cobrado ou pago sem você pedir.

## Cuidados

- Não guarde senhas, chaves de acesso nem dados de cartão ou de banco nos arquivos desta pasta.
- Se usar Git, deixe os seus arquivos preenchidos (`memoria/*.md`, `identidade/visual.md`, `*/contexto.md` e `saidas/`) fora de repositórios públicos: eles têm os dados da sua empresa.
