# Win OS v2 · rascunho para aprovação do Lima

> Documento interno da Produção & Tecnologia (Agente 4), 09/12/2026. **Não vai para o comprador.** Nada foi publicado, nada foi trocado na Kiwify e nada foi commitado: a v2 existe só nesta pasta (`win-os/produto-win-os-v2/`). O produto atual (`produto-win-os/` e `produto-win-os-final.zip`) continua intacto.

## 1. Número final (para o site, setor de Mídia)

**5 gerentes e 48 skills.** Preço continua R$ 47.

| Gerente | Skills | Composição |
|---|---|---|
| Marketing | 23 | gerente + 4 coordenações (Tráfego Pago, Social Media, Site e Google, Vídeo e Criativos) + 18 especialistas |
| Comercial | 7 | gerente + 1 coordenação (Jornada do Cliente) + 5 especialistas |
| Financeiro | 5 | gerente + 4 especialistas |
| Administração | 5 | gerente + 4 especialistas |
| Produção & Tecnologia | 8 | gerente + 7 especialistas |
| **Total** | **48** | 5 gerentes + 5 coordenações + 38 especialistas |

Cada skill vira **um prompt de copiar e colar** (ChatGPT, Claude, Gemini). O Nexus continua com **5 perguntas**, como o site já promete ("Pergunta 1 de 5"), e passa a indicar qual dos 48 prompts usar.

O que o site diz hoje e muda: "60 skills e 4 gerentes" → "48 skills e 5 gerentes"; "60 skills nas 4 áreas do negócio" → "48 skills nos 5 setores da empresa"; a lista de 60 tarefas e as 4 pastas (`lib/conteudo.ts`, seção "Quatro gerentes, 60 skills") → a lista da seção 3 abaixo. A página de checkout da Kiwify também cita "60 skills" e só o Lima tem acesso a ela.

## 2. Estrutura da pasta

```
produto-win-os-v2/
├── 00-INICIAR-NEXUS.md            ← cola primeiro: 5 perguntas, monta o DNA, indica o prompt certo
├── 00-GUIA-DE-INSTALACAO.md       ← passo a passo (manual e .zip), Projetos/Gems, bônus
├── 00-CONTEXTO-DO-NEGOCIO.md      ← modelo do DNA (9 seções que os prompts leem)
├── 01-Gerente-de-Marketing/            23 prompts (00 = gerente)
├── 02-Gerente-Comercial/                7 prompts
├── 03-Gerente-Financeiro/               5 prompts
├── 04-Gerente-de-Administracao/         5 prompts
├── 05-Gerente-de-Producao-e-Tecnologia/ 8 prompts
├── BONUS-Claude-Code/             ← as 48 skills limpas no formato do Claude Code, com Nexus e modelos
│   ├── CLAUDE.md · LEIA-ME-BONUS.md
│   ├── .claude/skills/ (48)
│   ├── coordenador/ (papel.md, organograma.md)
│   └── memoria/ · identidade/ · <setor>/  (só modelos .example.md)
├── LEIAME-RASCUNHO.md             ← este arquivo (NÃO vai para o comprador)
└── _interno/                      ← NÃO vai para o comprador
    ├── montar_v2.py               (gera os prompts, o bônus e o Nexus a partir das skills internas)
    ├── modelo-00-INICIAR-NEXUS.md (texto-base do Nexus; a lista dos 48 é inserida pelo script)
    └── registro-de-limpeza.md     (o que saiu de cada skill)
```

**Formato de cada prompt:** cabeçalho para o comprador (gerente, tipo, para que serve, quando usar, como usar) e, abaixo da linha, o texto para colar: papel, 4 regras fixas (eu sou o CEO; cada "skill" citada é um prompt da pasta; uma pergunta por vez, nunca inventar números; só rascunha, nada sai sem aprovação), o procedimento da skill e "Comece agora". Os caminhos de arquivo das skills (`/memoria/negocio.md`, `/marketing/contexto.md`, `/saidas/...`) viraram "a seção **Negócio** / **Marketing** do Contexto do Negócio" e "entregue nesta conversa". Quando uma skill chama outra, o prompt diz o nome exato do outro prompt (ex.: **Comercial 04 · Proposta comercial**). O `00` de cada pasta lista todos os prompts daquela pasta.

**Como refazer:** se as skills internas mudarem, rode `python _interno/montar_v2.py` dentro da v2. Ele só lê `win-os/.claude/skills/` e reescreve os 48 prompts, as 48 skills do bônus, o `00-INICIAR-NEXUS.md` e o registro. O guia, o modelo do contexto e os arquivos de apoio do bônus são escritos à mão e o script não mexe neles. Ele para com erro se encontrar "Creative", "Win OS" (dentro das skills), "vidIQ", "Remotion", "Supabase", "Broker", "Precifica" ou "2026" no texto limpo.

## 3. As 48 skills por gerente

**Marketing (23) · `01-Gerente-de-Marketing`**

| Prompt | Skill interna |
|---|---|
| Marketing 00 · Gerente de Marketing | marketing-gerente |
| Marketing 01 · Tráfego Pago · Coordenação | marketing-trafego-pago |
| Marketing 02 · Tráfego Pago · Estrutura de campanha | marketing-trafego-pago-estrutura-campanha |
| Marketing 03 · Tráfego Pago · Copy do anúncio | marketing-trafego-pago-copy-anuncio |
| Marketing 04 · Tráfego Pago · Otimização de campanha | marketing-trafego-pago-otimizacao |
| Marketing 05 · Tráfego Pago · Relatório de resultados | marketing-trafego-pago-relatorio |
| Marketing 06 · Social Media · Coordenação | marketing-social-media |
| Marketing 07 · Social Media · Pesquisa de conteúdo | marketing-social-media-pesquisa-conteudo |
| Marketing 08 · Social Media · Pauta e calendário | marketing-social-media-pauta |
| Marketing 09 · Social Media · Formato e layout do post | marketing-social-media-design |
| Marketing 10 · Social Media · Legenda | marketing-social-media-legenda |
| Marketing 11 · Social Media · Post no Google Meu Negócio | marketing-social-media-gmn-post |
| Marketing 12 · Site e Google · Coordenação | marketing-site-gmn |
| Marketing 13 · Site e Google · Criação de site | marketing-site-gmn-criacao-site |
| Marketing 14 · Site e Google · Construção do site | marketing-site-gmn-frontend |
| Marketing 15 · Site e Google · Manutenção de site | marketing-site-gmn-manutencao-site |
| Marketing 16 · Site e Google · Perfil no Google Meu Negócio | marketing-site-gmn-perfil-gmn |
| Marketing 17 · Site e Google · Otimização do Google Meu Negócio | marketing-site-gmn-otimizacao-gmn |
| Marketing 18 · Vídeo e Criativos · Coordenação | marketing-video-criativos |
| Marketing 19 · Vídeo e Criativos · Briefing e roteiro | marketing-video-criativos-briefing |
| Marketing 20 · Vídeo e Criativos · Produção de vídeo | marketing-video-criativos-video |
| Marketing 21 · Vídeo e Criativos · Imagem e arte | marketing-video-criativos-imagem |
| Marketing 22 · Vídeo e Criativos · Adaptação para anúncio | marketing-video-criativos-adaptacao-trafego |

**Comercial (7) · `02-Gerente-Comercial`**

| Prompt | Skill interna |
|---|---|
| Comercial 00 · Gerente Comercial | comercial-gerente |
| Comercial 01 · Jornada do Cliente · Coordenação | comercial-jornada-cliente |
| Comercial 02 · Prospecção ativa | comercial-jornada-cliente-prospeccao |
| Comercial 03 · Qualificação de lead | comercial-jornada-cliente-qualificacao |
| Comercial 04 · Proposta comercial | comercial-jornada-cliente-proposta |
| Comercial 05 · Onboarding de cliente | comercial-jornada-cliente-onboarding |
| Comercial 06 · Retenção de cliente | comercial-jornada-cliente-retencao |

**Financeiro (5) · `03-Gerente-Financeiro`**

| Prompt | Skill interna |
|---|---|
| Financeiro 00 · Gerente Financeiro | financeiro-gerente |
| Financeiro 01 · Fluxo de caixa | financeiro-fluxo-caixa |
| Financeiro 02 · Precificação | financeiro-precificacao |
| Financeiro 03 · Relatório financeiro | financeiro-relatorio |
| Financeiro 04 · Cobrança | financeiro-cobranca |

**Administração (5) · `04-Gerente-de-Administracao`**

| Prompt | Skill interna |
|---|---|
| Administração 00 · Gerente de Administração | administracao-gerente |
| Administração 01 · Documentos e contratos | administracao-documentos |
| Administração 02 · Processos e checklists | administracao-processos |
| Administração 03 · Comunicação interna | administracao-comunicacao-interna |
| Administração 04 · Logística de eventos | administracao-logistica-eventos |

**Produção & Tecnologia (8) · `05-Gerente-de-Producao-e-Tecnologia`**

| Prompt | Skill interna |
|---|---|
| Produção & Tecnologia 00 · Gerente de Produção & Tecnologia | producao-tecnologia-gerente |
| Produção & Tecnologia 01 · Descoberta de produto | producao-tecnologia-descoberta |
| Produção & Tecnologia 02 · Escopo do MVP | producao-tecnologia-escopo-mvp |
| Produção & Tecnologia 03 · Arquitetura e tecnologia | producao-tecnologia-arquitetura |
| Produção & Tecnologia 04 · Planejamento do projeto | producao-tecnologia-planejamento |
| Produção & Tecnologia 05 · Desenvolvimento | producao-tecnologia-desenvolvimento |
| Produção & Tecnologia 06 · Qualidade e testes | producao-tecnologia-qualidade |
| Produção & Tecnologia 07 · Lançamento e feedback | producao-tecnologia-lancamento |

## 4. O que foi limpo

Detalhe skill por skill em `_interno/registro-de-limpeza.md`. Em resumo:

- **Nome e dados da Creative** em 38 das 48 skills: "Creative Marketing" virou "a empresa"; o "papel da Creative no funil" e a "Creative como agência de geração de leads" viraram texto genérico (o gerente de Marketing ganhou uma nota para quem não é agência: "cliente" = o cliente final do comprador).
- **Diferenciais, tom e padrão visual da Creative**: acompanhamento próximo, gestão participativa, relatórios semanais e mensais como diferencial, tom de voz, fundo escuro com texto claro, exemplo de mensagem. Viraram "o que estiver na seção Negócio / Tom de voz / Identidade visual".
- **Metas e exemplos internos**: "+10 clientes, +R$ 10 mil/mês", curso presencial e a data de novembro, exemplos de corretor e imóvel.
- **Ferramentas e pacotes de terceiros**: seção "Skills complementares" (33 skills) e "Skills de apoio" (3), rotas para o motor de Instagram `ig`, `insta-*`, `yt-*`, `marketing-copy-vsl`, conector vidIQ, Remotion e o método de motion por código, arquivo interno de base de vídeo e design.
- **Regras de segurança** que estavam na tabela de apoio (Supabase) ficaram genéricas no gerente de Produção & Tecnologia; o gerente Financeiro ganhou regras explícitas (R$, português, sem orientação tributária, só dados informados pelo CEO, nunca conectar banco).
- **Não havia** nas 48: IDs de conta, telefones, e-mails, chaves, links internos, nomes de clientes, Lima ou Rejane. A varredura final no que vai ao comprador não encontrou Creative, Lima, Rejane, Fortaleza, vidIQ, Remotion, Supabase, Broker, Precifica nem caminhos locais.

## 5. Origem das skills (o que ficou fora e as dúvidas)

Há **130 pastas** em `win-os/.claude/skills/`. O organograma interno diz 65 na árvore + 65 de apoio, mas a contagem real é 62 + 68 (o desenho do Marketing tem 37 e a tabela diz 40). Vale corrigir o organograma interno depois; não mexi nele.

| Grupo | Qtd | Entra na v2? | Por quê |
|---|---|---|---|
| Skills nossas da árvore dos 5 gerentes | 48 | **Sim** | Sem autor ou licença externa; escritas para o Win OS |
| Motor de Instagram `ig` + 13 `ig-*` | 14 | Não | claude-ig (NicoJunk, MIT): pacote externo |
| Apoio de terceiros com autor/licença | 48 | Não | `insta-*` (13) e `yt-*` (11) de Jakeschincariol, `marketing-copy-vsl` (copy-thief), coreyhaines31 (copywriting, cro, schema, ai-seo, pricing, company-cfo), Anthropic (financial-statements, variance-analysis, webapp-testing), obra/superpowers, addyosmani, mattpocock, wshobson, Supabase, Vercel, Cloudflare, pbakaus (impeccable), LottieFiles, Remotion (3) |
| **Dúvida:** apoio em português sem autor nem licença | 20 | Não (decisão do Lima) | Entraram em 26/09 no commit "add new Claude skills"; o organograma as classifica como apoio; algumas dizem "inspirada em" material de terceiros |

As 20 em dúvida: marketing-art-director, marketing-brand-guardian (tem logos da Creative e do Win OS), marketing-canvas-designer, marketing-carousel-architect, marketing-storytelling-copy, design-3d-product-mockup, design-commercial-pitch-deck, design-data-infographics, design-motion-storyboard, design-system-tokens, design-ui-ux-conversion, social-calendar-matrix, social-media-graphic-engine, social-media-trend-radar, content-repurposing-engine, copywriting-hook-master, engagement-direct-funnel, motion-social-video ("inspirada no Remotion"), frontend-design ("inspirada nas diretrizes oficiais da Anthropic"), web-design-guidelines ("inspirada na suíte da Vercel Labs").

## 6. Cruzamento com os 60 prompts antigos

Os 60 prompts atuais saem todos do mesmo molde do `build_product.py`: título e 4 diretrizes genéricas (cerca de 900 bytes cada). Os 48 da v2 trazem procedimento, regras e entrega de cada tarefa, então mesmo onde há equivalente a v2 é bem mais completa.

**Resultado:** 15 cobertos, 22 parciais, 23 sem equivalente. A área "04 · Gestão Estratégica" não tem gerente na v2 e é onde estão mais lacunas (9 de 15).

| # | Prompt antigo | Na v2 | Prompt novo |
|---|---|---|---|
| MV 01 | Calendário editorial 30 dias | Coberto | Marketing 08 |
| MV 02 | Script de vendas WhatsApp | Parcial | Comercial 03 (roteiro da primeira conversa) e 04 |
| MV 03 | Copy para landing page | Parcial | Marketing 13 e 14 (estrutura e construção do site) |
| MV 04 | Funil de vendas perpétuo | Parcial | Comercial 01 + Marketing 02 |
| MV 05 | Anúncios Meta Ads criativos | Coberto | Marketing 02, 03 e 22 |
| MV 06 | Anúncios Google Ads intenção | Coberto | Marketing 02 e 03 |
| MV 07 | Sequência de e-mail de boas-vindas | Parcial | Comercial 05 (boas-vindas de cliente que fechou; sem sequência de e-mail) |
| MV 08 | Recuperação de carrinho abandonado | Sem equivalente | — |
| MV 09 | Mapeamento do cliente ideal (ICP) | Parcial | Comercial 02 e Marketing 02 (público-alvo) |
| MV 10 | Roteiro para Reels e TikTok | Coberto | Marketing 19 e 20 |
| MV 11 | Proposta comercial B2B | Coberto | Comercial 04 |
| MV 12 | Script de up-sell | Sem equivalente | — |
| MV 13 | Campanha de Black Friday | Sem equivalente | (dá para montar com Marketing 02 + 08, sem prompt próprio) |
| MV 14 | Mensagem de reativação de clientes | Parcial | Comercial 06 |
| MV 15 | Gestão de crise e reputação | Parcial | Marketing 17 (avaliações no Google) |
| FC 01 | Estruturação do fluxo de caixa | Coberto | Financeiro 01 |
| FC 02 | Precificação de produtos e serviços | Coberto | Financeiro 02 |
| FC 03 | Análise de lucratividade | Parcial | Financeiro 03 (margem) e 02 |
| FC 04 | Política de cobrança e inadimplência | Coberto | Financeiro 04 |
| FC 05 | Projeção financeira anual | Parcial | Financeiro 01 (projeção de caixa) |
| FC 06 | Redução de custos operacionais | Sem equivalente | — |
| FC 07 | Modelo de comissionamento | Sem equivalente | — |
| FC 08 | DRE simplificado | Parcial | Financeiro 03 |
| FC 09 | Gestão de capital de giro | Parcial | Financeiro 01 |
| FC 10 | Auditoria de assinaturas e ferramentas | Sem equivalente | — |
| FC 11 | Política de descontos | Parcial | Financeiro 02 |
| FC 12 | Relatório financeiro mensal | Coberto | Financeiro 03 |
| FC 13 | Planejamento tributário básico | Sem equivalente | (e o Financeiro da v2 tem a regra "sem orientação tributária") |
| FC 14 | Cálculo de ROI de marketing | Parcial | Financeiro 03 (CAC) + Marketing 05 |
| FC 15 | Fundo de reserva emergencial | Sem equivalente | — |
| GP 01 | Criação de POP | Coberto | Administração 02 |
| GP 02 | Onboarding de novos funcionários | Parcial | Administração 02 e 03 |
| GP 03 | Checklist de abertura e fechamento | Coberto | Administração 02 |
| GP 04 | SLA de atendimento ao cliente | Parcial | Administração 02 |
| GP 05 | Rotina de reuniões semanais | Parcial | Administração 03 |
| GP 06 | Avaliação de desempenho da equipe | Sem equivalente | — |
| GP 07 | Offboarding e demissão | Sem equivalente | — |
| GP 08 | Treinamento de atendimento | Sem equivalente | — |
| GP 09 | Gestão de chamados e suporte | Sem equivalente | — |
| GP 10 | Mapeamento da jornada do cliente | Coberto | Comercial 01 |
| GP 11 | Auditoria de qualidade das entregas | Sem equivalente | (Produção & Tecnologia 06 só cobre produto digital) |
| GP 12 | Padronização de documentos | Coberto | Administração 01 |
| GP 13 | Plano de continuidade do negócio | Sem equivalente | — |
| GP 14 | Gestão de tarefas e prazos | Parcial | Produção & Tecnologia 04 e Administração 02 |
| GP 15 | Política de home office | Coberto | Administração 01 (políticas internas) |
| GE 01 | OKRs trimestrais | Sem equivalente | — |
| GE 02 | Análise SWOT | Sem equivalente | — |
| GE 03 | Pesquisa de concorrentes | Parcial | Marketing 07 e Produção & Tecnologia 01 |
| GE 04 | Estratégia de escala e crescimento | Sem equivalente | — |
| GE 05 | Pitch deck para parceiros | Sem equivalente | — |
| GE 06 | Cultura organizacional | Sem equivalente | — |
| GE 07 | Plano de metas anuais | Sem equivalente | — |
| GE 08 | Pivotagem de produto | Parcial | Produção & Tecnologia 01 |
| GE 09 | Análise de tendências de mercado | Parcial | Marketing 07 |
| GE 10 | Novas linhas de receita | Parcial | Produção & Tecnologia 01 |
| GE 11 | Estratégia de fidelização | Coberto | Comercial 06 |
| GE 12 | Alinhamento de sócios | Sem equivalente | — |
| GE 13 | Gestão de inovação | Parcial | Produção & Tecnologia 01 |
| GE 14 | Preparação para franquia ou filial | Sem equivalente | — |
| GE 15 | Revisão do modelo de negócio | Sem equivalente | — |

(MV = Marketing e Vendas, FC = Financeiro e Controle, GP = Governança e Processos, GE = Gestão Estratégica.)

**Sobras (Lima decide):** os 23 sem equivalente podem (a) ficar fora, (b) ir como "Bônus · prompts rápidos" do jeito que estão (são só título + 4 diretrizes), ou (c) virar skills de verdade num próximo ciclo, começando pelos mais procurados (OKRs, SWOT, carrinho abandonado, up-sell, comissionamento). Recomendo (a) agora e (c) depois: levar os genéricos ao lado dos 48 completos deixa o produto desigual e pode confundir a contagem do site.

## 7. Entrega ao comprador: como é hoje e o que mudar

**Como é hoje (pelo que dá para ver nos arquivos):**
- A venda é pela **Kiwify** (`pay.kiwify.com.br/lYkLOmo`; o site trocou o link do Asaas pela Kiwify no commit 6876124). Termos e privacidade dizem "pagamento e entrega da compra" pela Kiwify.
- O que o comprador recebe é, muito provavelmente, o **`produto-win-os-final.zip`** cadastrado na Kiwify: 64 arquivos, 52 KB, conteúdo de 26/09 (os 3 arquivos `00`, as 4 pastas de 15 prompts e também o `build_product.py`, um script interno que não precisava ir). **Só dá para confirmar no painel da Kiwify**, que é do Lima.
- O `win-os-backend/` **não é a entrega atual**: ele foi feito para a Hotmart (`POST /webhook/hotmart`), cria um token por compra mas não entrega esse token a ninguém (devolve na resposta do webhook, com um aviso no código de que isso precisa sair antes de produção), e o `GET /install/{token}` baixa o **repositório privado inteiro** `soulimajr/win-os` (com as skills internas, saídas e dados da Creative). **Não deve ser ligado como está.**

**Para trocar para a v2 (só com o OK do Lima):**
1. Gerar o zip a partir de `produto-win-os-v2/` **sem** `LEIAME-RASCUNHO.md` e **sem** `_interno/` (ex.: `Win-OS-v2.zip`, guardado ao lado do zip antigo, sem apagar nada). Hoje a pasta que vai ao comprador tem 3 arquivos `00`, 48 prompts e o bônus (48 skills + 13 arquivos de apoio).
2. Lima troca o arquivo do produto no painel da Kiwify e ajusta a página de checkout ("60 skills").
3. Lima decide se quem já comprou recebe a v2 (o site promete "Atualizações do produto"; na Kiwify isso é trocar o arquivo na área de membros ou mandar um e-mail aos compradores).
4. Mídia troca os textos do site (14 trechos em 7 arquivos, a seção das 4 pastas de 15, a animação de 60 pontos em 4 centros e a capa) para "5 gerentes e 48 skills".
5. O zip antigo e a pasta `produto-win-os/` ficam guardados até a v2 estar no ar e conferida.
6. Se um dia a entrega passar pelo backend: repositório ou branch só com o produto (nunca o repositório interno), webhook da Kiwify no lugar da Hotmart, token fora da resposta e envio do link por e-mail ao comprador.

## 8. Decisões que ficam com o Lima

> **09/12, noite:** o Lima aprovou a v2 com 5 gerentes e 48 skills para teste ("Aprovo, pode testar") e seguiu as recomendações dos itens 2 e 3: os 23 prompts antigos sem equivalente e as 20 skills sem autor ficam fora. O teste está na seção 10. A troca na Kiwify (item 5) continua esperando o OK dele.

1. **Número do site:** "5 gerentes e 48 skills" (Mídia só troca depois do OK).
2. **Sobras dos 60 antigos:** fora agora e viram skills depois (recomendado), ou bônus genérico.
3. **As 20 skills de apoio em português sem autor:** continuam fora (recomendado) ou passam por checagem de origem e limpeza para entrar numa próxima versão.
4. **Bônus do Claude Code:** levar junto (recomendado: custo zero, mesmo conteúdo) ou entregar só os prompts.
5. **Troca na Kiwify** e se quem já comprou recebe a v2.
6. **Backend:** fica desligado como está (recomendado) até ser refeito para a Kiwify.

## 9. Pontos de atenção

- A v2 foi testada no Claude e no Gemini em 09/12 (seção 10). O ChatGPT ficou num roteiro para o Lima rodar na conta dele.
- Os prompts do Marketing citam Meta Ads e Google Ads, como as skills internas. Isso é genérico, não é dado da Creative.
- A pasta `win-os/` é um repositório Git (`soulimajr/win-os`); a v2 está fora do controle de versão e nada foi commitado.

## 10. Teste de 09/12/2026 com empresa fictícia

**Como foi feito.** Empresa fictícia: **Odonto Aurora**, clínica odontológica em Campinas (nenhum dado da Creative nem de cliente). Foi seguido o caminho do comprador: colar o `00-INICIAR-NEXUS`, responder as 5 perguntas, guardar o DNA (o `00-CONTEXTO-DO-NEGOCIO`) e depois colar DNA + prompt + pedido numa conversa nova.
- **Claude:** conversa limpa, sem o contexto do Win OS interno (um assistente que recebeu só o texto colado, como o comprador faria). Cada prompt teve 2 mensagens: o pedido e uma resposta curta à primeira pergunta.
- **Gemini:** na conta do Lima, que já estava logada no Chrome. Nenhuma conta criada, nenhum login, nenhum termo aceito. Ficaram 2 conversas no histórico dele ("Início do Win OS" e "Copy de Implante").
- **ChatGPT:** não testado. O Chrome estava logado na conta de outra pessoa, não na do Lima. Ficou no roteiro `win-os/saidas/2026-12-09/producao-tecnologia/roteiro-teste-chatgpt-win-os-v2.md`.
- Textos colados e DNA gerado: `_interno/teste-2026-12-09/`.

**Nexus**

| O que foi conferido | Claude | Gemini |
|---|---|---|
| Apresenta-se e faz a Pergunta 1 de 5 | passou | passou |
| Uma pergunta por vez, de 1 a 5, na ordem | passou (aprofundou uma resposta curta) | passou |
| DNA no modelo, com **[a completar]** onde faltou | passou | passou, com ressalva: preencheu "Diferenciais" com fatos que o dono disse (6 anos, avaliação abatida, 12x); não inventou número |
| Oferece completar o DNA e deixa seguir | passou | passou |
| Indica o prompt pelo nome exato | 9 de 9 certos, com ordem pelo gargalo | 3 de 3 certos |

**Prompts no Claude** (pelo menos 1 de cada gerente e mais 3 de Marketing)

| Prompt | Pedido | Nexus indicou certo | Usou o contexto | Citou o que o comprador não tem |
|---|---|---|---|---|
| Marketing 03 · Copy do anúncio | anúncio de implante | sim | sim: avaliação de R$ 150, raio de 5 km, medo e vergonha; sem o preço do implante, como pedido | não |
| Marketing 08 · Pauta e calendário | pauta do mês | sim | sim: 3 posts por semana feitos pelo sobrinho, alerta sobre o gargalo do orçamento | não (indicou Marketing 18 e Marketing 10 pelo nome) |
| Marketing 17 · Otimização do Google Meu Negócio | resposta a avaliação de 1 estrela | sim | sim: avisou que o Tom de voz está vazio, sem preço e sem dado da paciente | não |
| Marketing 19 · Briefing e roteiro | Reels do alinhador | sim | sim: público, avaliação, quem grava | não (indicou Marketing 20 e 21) |
| Comercial 00 · Gerente Comercial | fechar mais tratamentos | sim | sim: 3 de 10, retorno de orçamento | **falhou:** chamou os prompts de "funcionário" |
| Comercial 03 · Qualificação de lead | filtro no WhatsApp | sim | sim: R$ 3.800, 12x, a recepcionista | não (indicou Comercial 04) |
| Financeiro 02 · Precificação | preço do alinhador | sim | sim: faixas marcadas como suposição, sem fixar preço | não |
| Administração 02 · Processos e checklists | checklist da recepção | sim | sim: separou o confirmado da sugestão | não |
| Produção & Tecnologia 01 · Descoberta de produto | app de lembrete de limpeza | sim | sim: recomendou não construir e testar pelo WhatsApp | **falha leve:** citou o próximo prompt sem o nome exato |

**Prompt no Gemini:** Marketing 03 · Copy do anúncio. Perguntou o diferencial e depois entregou 3 variações com a avaliação de R$ 150 e o 12x, sem o preço do implante, com as suposições marcadas. Passou.

**O que foi corrigido** (no `_interno/montar_v2.py`, valendo para os 48 prompts):
1. A regra fixa de cada prompt agora manda falar sempre "prompt" (nunca "skill" ou "funcionário") e usar o nome exato em negrito, com um exemplo da própria pasta.
2. O "Para que serve" do cabeçalho dos gerentes e das coordenações não diz mais "skill funcionária certa" nem "funcionário certo": agora é "o prompt certo".
3. Reteste no Claude depois da correção: Comercial 00 e Produção & Tecnologia 01 passaram, com os nomes exatos e sem "funcionário".

**Observado e não corrigido** (decisão de produto, fica para o Lima):
- Pedido vago no Comercial passa por 3 colagens: Nexus, Comercial 00, Comercial 01 e só então o especialista. É o desenho de gerente e coordenação na frente. Quando o pedido é claro, o Nexus já manda direto ao especialista (no teste, o filtro de WhatsApp foi direto ao Comercial 03). Se o Lima quiser, os gerentes podem passar a indicar o especialista direto.
- Os prompts perguntam uma coisa por vez antes de entregar, então a primeira entrega costuma vir na 2ª ou 3ª mensagem. Funciona; vale pôr no guia a dica de responder "o resto você assume e marca como suposição" para ir mais rápido.
- O texto colado ainda tem as palavras "skill" e "funcionário" no meio do procedimento, explicadas pela regra fixa. No reteste a IA não as repetiu.

**Decisões da Diretoria depois do teste (09/12)**
- **Dica no guia:** o `00-GUIA-DE-INSTALACAO.md` ganhou a seção "Dica: receba o rascunho mais rápido". Ela diz para responder só o que souber e deixar a IA assumir o resto, marcando como suposição, e traz a frase pronta para colar.
- **Fluxo do Comercial fica como está:** pedido claro vai direto ao especialista e pedido vago passa pelo gerente. Nada foi mudado nos prompts.
- **Zip de rascunho refeito** em `win-os/saidas/2026-12-09/producao-tecnologia/Win-OS-v2-rascunho.zip`, no lugar do anterior: 112 arquivos e 178 KB, sem `_interno/`, sem este LEIAME e sem `.py`. A varredura do conteúdo não achou Creative, Lima, Rejane, Fortaleza, vidIQ, Remotion, Supabase nem caminho local.
- A troca na Kiwify e o teste no ChatGPT continuam com o Lima. A troca só vem depois da prévia do site feita pela Mídia.
