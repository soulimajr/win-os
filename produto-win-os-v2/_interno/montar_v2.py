# -*- coding: utf-8 -*-
"""Monta o rascunho do Win OS v2 a partir das skills internas.

USO INTERNO — este arquivo NÃO vai para o comprador (ele cita os dados
que são retirados das skills).

O que faz:
  1. Copia as 48 skills NOSSAS da árvore dos 5 gerentes de
     win-os/.claude/skills/ para BONUS-Claude-Code/.claude/skills/,
     limpando dados da Creative e dos clientes.
  2. Gera um prompt de copiar e colar por skill (ChatGPT, Claude, Gemini)
     nas pastas 01..05 de cada gerente.
  3. Escreve o registro do que foi limpo em _interno/registro-de-limpeza.md.
  4. Monta 00-INICIAR-NEXUS.md a partir de _interno/modelo-00-INICIAR-NEXUS.md,
     com a lista dos prompts por gerente.

Só lê win-os/.claude/skills/. Não altera nada fora de produto-win-os-v2/.
Rodar de novo sobrescreve só os arquivos gerados por ele.
"""

import re
from pathlib import Path

V2 = Path(__file__).resolve().parent.parent
WIN_OS = V2.parent
SRC = WIN_OS / ".claude" / "skills"
BONUS_SKILLS = V2 / "BONUS-Claude-Code" / ".claude" / "skills"
LOG = V2 / "_interno" / "registro-de-limpeza.md"
MODELO_NEXUS = V2 / "_interno" / "modelo-00-INICIAR-NEXUS.md"

# --------------------------------------------------------------------------
# Inventário: gerente -> pasta, e skills em ordem (nº do prompt, skill, rótulo)
# --------------------------------------------------------------------------
GERENTES = [
    ("Marketing", "01-Gerente-de-Marketing", [
        ("marketing-gerente", "Gerente de Marketing"),
        ("marketing-trafego-pago", "Tráfego Pago · Coordenação"),
        ("marketing-trafego-pago-estrutura-campanha", "Tráfego Pago · Estrutura de campanha"),
        ("marketing-trafego-pago-copy-anuncio", "Tráfego Pago · Copy do anúncio"),
        ("marketing-trafego-pago-otimizacao", "Tráfego Pago · Otimização de campanha"),
        ("marketing-trafego-pago-relatorio", "Tráfego Pago · Relatório de resultados"),
        ("marketing-social-media", "Social Media · Coordenação"),
        ("marketing-social-media-pesquisa-conteudo", "Social Media · Pesquisa de conteúdo"),
        ("marketing-social-media-pauta", "Social Media · Pauta e calendário"),
        ("marketing-social-media-design", "Social Media · Formato e layout do post"),
        ("marketing-social-media-legenda", "Social Media · Legenda"),
        ("marketing-social-media-gmn-post", "Social Media · Post no Google Meu Negócio"),
        ("marketing-site-gmn", "Site e Google · Coordenação"),
        ("marketing-site-gmn-criacao-site", "Site e Google · Criação de site"),
        ("marketing-site-gmn-frontend", "Site e Google · Construção do site"),
        ("marketing-site-gmn-manutencao-site", "Site e Google · Manutenção de site"),
        ("marketing-site-gmn-perfil-gmn", "Site e Google · Perfil no Google Meu Negócio"),
        ("marketing-site-gmn-otimizacao-gmn", "Site e Google · Otimização do Google Meu Negócio"),
        ("marketing-video-criativos", "Vídeo e Criativos · Coordenação"),
        ("marketing-video-criativos-briefing", "Vídeo e Criativos · Briefing e roteiro"),
        ("marketing-video-criativos-video", "Vídeo e Criativos · Produção de vídeo"),
        ("marketing-video-criativos-imagem", "Vídeo e Criativos · Imagem e arte"),
        ("marketing-video-criativos-adaptacao-trafego", "Vídeo e Criativos · Adaptação para anúncio"),
    ]),
    ("Comercial", "02-Gerente-Comercial", [
        ("comercial-gerente", "Gerente Comercial"),
        ("comercial-jornada-cliente", "Jornada do Cliente · Coordenação"),
        ("comercial-jornada-cliente-prospeccao", "Prospecção ativa"),
        ("comercial-jornada-cliente-qualificacao", "Qualificação de lead"),
        ("comercial-jornada-cliente-proposta", "Proposta comercial"),
        ("comercial-jornada-cliente-onboarding", "Onboarding de cliente"),
        ("comercial-jornada-cliente-retencao", "Retenção de cliente"),
    ]),
    ("Financeiro", "03-Gerente-Financeiro", [
        ("financeiro-gerente", "Gerente Financeiro"),
        ("financeiro-fluxo-caixa", "Fluxo de caixa"),
        ("financeiro-precificacao", "Precificação"),
        ("financeiro-relatorio", "Relatório financeiro"),
        ("financeiro-cobranca", "Cobrança"),
    ]),
    ("Administração", "04-Gerente-de-Administracao", [
        ("administracao-gerente", "Gerente de Administração"),
        ("administracao-documentos", "Documentos e contratos"),
        ("administracao-processos", "Processos e checklists"),
        ("administracao-comunicacao-interna", "Comunicação interna"),
        ("administracao-logistica-eventos", "Logística de eventos"),
    ]),
    ("Produção & Tecnologia", "05-Gerente-de-Producao-e-Tecnologia", [
        ("producao-tecnologia-gerente", "Gerente de Produção & Tecnologia"),
        ("producao-tecnologia-descoberta", "Descoberta de produto"),
        ("producao-tecnologia-escopo-mvp", "Escopo do MVP"),
        ("producao-tecnologia-arquitetura", "Arquitetura e tecnologia"),
        ("producao-tecnologia-planejamento", "Planejamento do projeto"),
        ("producao-tecnologia-desenvolvimento", "Desenvolvimento"),
        ("producao-tecnologia-qualidade", "Qualidade e testes"),
        ("producao-tecnologia-lancamento", "Lançamento e feedback"),
    ]),
]

INFO = {}  # skill -> dict(gerente, pasta, num, rotulo, label, arquivo)
for gerente, pasta, itens in GERENTES:
    for num, (skill, rotulo) in enumerate(itens):
        INFO[skill] = {
            "gerente": gerente,
            "pasta": pasta,
            "num": num,
            "rotulo": rotulo,
            "label": f"{gerente} {num:02d} · {rotulo}",
        }


def slug(texto: str) -> str:
    tabela = str.maketrans("áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ", "aaaaeeiooouc" "AAAAEEIOOOUC")
    t = texto.translate(tabela).lower().replace("&", "e")
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-")


for skill, d in INFO.items():
    d["arquivo"] = f"{d['num']:02d}-{slug(d['rotulo'])}.md"


# --------------------------------------------------------------------------
# 1. Limpeza das skills (vale para o bônus do Claude e para os prompts)
# --------------------------------------------------------------------------
# Trocas específicas por skill: (texto antigo, texto novo, o que foi limpo)
ESPECIFICAS = {
    "administracao-gerente": [
        ("| Logística de evento (ex: o curso presencial) |",
         "| Logística de evento (ex: curso, workshop, lançamento) |",
         "exemplo do curso presencial da Creative"),
    ],
    "administracao-logistica-eventos": [
        ("(ex: o curso presencial)", "(ex: curso, workshop ou lançamento)",
         "exemplo do curso presencial da Creative"),
        ("Leia `/memoria/negocio.md` (meta: fechar local do curso presencial em novembro/2026) e",
         "Leia `/memoria/negocio.md` (metas registradas) e",
         "meta interna da Creative (local do curso, novembro/2026)"),
    ],
    "administracao-documentos": [
        ("termos que protegem a Creative.", "termos que protegem a empresa.", "nome da Creative"),
        ("documentos anteriores da Creative", "documentos anteriores da empresa", "nome da Creative"),
    ],
    "administracao-processos": [
        ("como a Creative trabalha de fato", "como a empresa trabalha de fato", "nome da Creative"),
    ],
    "comercial-gerente": [
        ("lembre: a Creative **gera** leads, o Comercial os **converte**.",
         "lembre: o Marketing **gera** leads, o Comercial os **converte**.",
         "papel da Creative no funil"),
    ],
    "comercial-jornada-cliente": [
        ("Lembre sempre: a Creative (Marketing) **gera** o lead;",
         "Lembre sempre: o Marketing **gera** o lead;",
         "papel da Creative no funil"),
    ],
    "comercial-jornada-cliente-onboarding": [
        ("`/memoria/negocio.md` (diferenciais: acompanhamento do cliente, gestão participativa)",
         "`/memoria/negocio.md` (diferenciais registrados)",
         "diferenciais da Creative (acompanhamento, gestão participativa)"),
        ("(reforçando o diferencial de \"gestão participativa\")",
         "(reforçando os diferenciais registrados)",
         "diferencial \"gestão participativa\" da Creative"),
        ("(reforçando o diferencial de relatórios semanais/mensais)",
         "(alinhada aos diferenciais registrados)",
         "diferencial de relatórios semanais/mensais da Creative"),
    ],
    "comercial-jornada-cliente-proposta": [
        ("(diferenciais: acompanhamento do cliente, relatórios semanais/mensais, gestão participativa)",
         "(diferenciais registrados)",
         "lista dos 3 diferenciais da Creative"),
        ("(mostrando que a Creative entendeu a real necessidade)",
         "(mostrando que a empresa entendeu a real necessidade)", "nome da Creative"),
        ("diferenciais (reforçar os 3 já registrados: acompanhamento, relatórios, gestão participativa)",
         "diferenciais (reforçar os que estão registrados)",
         "lista dos 3 diferenciais da Creative"),
    ],
    "comercial-jornada-cliente-prospeccao": [
        ("dor específica que a Creative resolve", "dor específica que a empresa resolve", "nome da Creative"),
        ("(seguir o tom de voz da Creative — pessoal, consultivo, direto, como no exemplo registrado em `/memoria/tom-de-voz.md`)",
         "(seguir o tom de voz registrado em `/memoria/tom-de-voz.md`)",
         "descrição do tom de voz da Creative"),
    ],
    "comercial-jornada-cliente-qualificacao": [
        ("(ex: seguir o padrão do exemplo em `/memoria/tom-de-voz.md`: \"qual seria sua necessidade, você é X ou Y?\")",
         "(ex: \"qual seria sua necessidade, você é X ou Y?\")",
         "referência ao exemplo de mensagem da Creative"),
    ],
    "comercial-jornada-cliente-retencao": [
        ("`/memoria/negocio.md` (diferenciais: acompanhamento do cliente, relatórios)",
         "`/memoria/negocio.md` (diferenciais registrados)",
         "diferenciais da Creative"),
        ("ligadas aos diferenciais que a Creative promete entregar (acompanhamento, relatórios, gestão participativa).",
         "ligadas aos diferenciais que a empresa promete entregar.",
         "diferenciais da Creative"),
    ],
    "financeiro-relatorio": [
        ("`/memoria/negocio.md` (metas: +10 clientes, +R$10k/mês)",
         "`/memoria/negocio.md` (metas registradas)",
         "metas internas da Creative (+10 clientes, +R$ 10 mil/mês)"),
    ],
    "financeiro-gerente": [
        ("- Nunca executar qualquer movimentação financeira real.\n",
         "- Nunca executar qualquer movimentação financeira real.\n"
         "- Responder em português do Brasil e em reais (R$). Sem orientação tributária: impostos e obrigações fiscais ficam com o contador.\n"
         "- Usar só os dados que o CEO entregar (extrato, planilhas) — nunca conectar banco nem guardar senha ou token.\n",
         "regras gerais da tabela de apoio mantidas como regras do setor"),
    ],
    "marketing-gerente": [
        ("| Roteiro de **VSL**, página de vendas/landing page, advertorial ou pré-venda, revisão de copy de oferta para tráfego frio | `marketing-copy-vsl` (pacote externo copy-thief — regras de uso na seção \"Uso na Creative\" do próprio SKILL.md) |\n",
         "", "rota para marketing-copy-vsl (pacote externo copy-thief)"),
        ("| Conteúdo específico de **Instagram**: roteiro de Reel, hooks, sequência de Stories, carrossel, legenda com nota de qualidade, calendário de Instagram, análise/auditoria de perfil, concorrentes, estratégia, respostas a comentários, reaproveitar post em outras redes | `ig` (motor de Instagram → `ig-reel`, `ig-hook`, `ig-story`, `ig-carousel`, `ig-caption`, `ig-calendar`, `ig-analyze`, `ig-audit`, `ig-competitor`, `ig-strategy`, `ig-comment`, `ig-repurpose`, `ig-affiliate`) |\n",
         "", "rota para o motor de Instagram ig/ig-* (pacote externo claude-ig)"),
        ("| **Escrever** para o Instagram: roteiro de Reel com tempo por batida, legenda, carrossel, Stories, plano da semana, comentários em posts de outros, transformar conteúdo longo em posts | `insta-reel`, `insta-caption`, `insta-carousel`, `insta-story`, `insta-plan`, `insta-comment`, `insta-repurpose` (preferir estas ao `ig-*` equivalente) |\n",
         "", "rotas para insta-* (pacote externo instagram-agent)"),
        ("| Só no pacote `insta-*`: nota e reescrita do perfil, DMs, responder comentários do próprio post, pesquisa de Reels fora da curva do nicho, limpar texto com cara de IA | `insta-profile`, `insta-dm`, `insta-reply`, `insta-viral`, `insta-human` |\n",
         "", "rotas para insta-* (pacote externo instagram-agent)"),
        ("| Ler resultados: `insta-audit` para posts e métricas que o CEO colar; `ig-analyze` e `ig-audit` para dados pelo vidIQ e auditoria completa do perfil | `insta-audit`, `ig-analyze`, `ig-audit` |\n",
         "", "rotas para insta-audit/ig-analyze/ig-audit e conector vidIQ"),
        ("\n| **YouTube**: roteiro, título e capa, descrição e busca, capítulos, lista de cortes, Shorts a partir de vídeo longo, plano de publicação, comentários, retenção, auditoria de canal, vídeos fora da curva do nicho | `yt-script`, `yt-package`, `yt-seo`, `yt-chapters`, `yt-edit`, `yt-shorts`, `yt-plan`, `yt-comment`, `yt-retention`, `yt-audit`, `yt-viral` |\n\nAs regras de cada `insta-*` e `yt-*` estão no topo do próprio SKILL.md.\n",
         "", "rotas para yt-* (pacote externo youtube-agent)"),
        ("### Regras de uso do motor de Instagram (`ig` / `ig-*`)\nEssas skills vieram de um pacote externo (claude-ig) escrito para criadores alemães. Ao acioná-las pela Creative:\n- Entregar sempre em **português do Brasil**, no tom de voz de `/memoria/tom-de-voz.md` (peça da Creative) ou do cliente (peça de cliente), e na identidade visual da marca da peça (ver `marketing-brand-guardian`).\n- Ignorar gatilhos e exemplos em alemão e a exigência de aviso publicitário alemão: em conteúdo patrocinado ou de afiliado, usar a sinalização brasileira (ex.: \"#publi\", \"publicidade\", parceria paga identificada), conforme as regras do CONAR.\n- Nunca publicar, agendar, responder comentários ou enviar DMs de verdade — o pacote só rascunha; a publicação é sempre do CEO.\n- Dados do Instagram vêm do **conector vidIQ** (ver \"Fonte de dados na Creative\" em `.claude/skills/ig/SKILL.md`). Conta que não estiver conectada no vidIQ: avise o CEO e trabalhe com os dados que ele fornecer. Nunca adivinhar métricas.\n\n",
         "", "regras de uso do motor de Instagram (pacote externo, conector vidIQ, marketing-brand-guardian)"),
        ("- `/marketing/contexto.md`\n",
         "- `/marketing/contexto.md`\n\n"
         "**Quem é o \"cliente\":** se a empresa presta serviço de marketing para outros negócios, \"cliente\" é o negócio atendido. Se a empresa faz o marketing do próprio negócio, \"cliente\" é a própria empresa — use a mesma lógica em todos os funcionários.\n",
         "(acréscimo) nota para o comprador que não é agência"),
    ],
    "marketing-trafego-pago": [
        ("Lembre sempre do papel da Creative: **gerar leads** — a conversão em venda é do comercial do cliente.",
         "Lembre sempre do papel do Marketing no funil (salvo indicação contrária no contexto): **gerar leads** — a conversão em venda é do comercial.",
         "papel da Creative no funil"),
    ],
    "marketing-trafego-pago-estrutura-campanha": [
        ("Lembre sempre: o papel da Creative é **gerar leads** — a conversão em venda é do cliente.",
         "Lembre sempre: salvo indicação contrária no contexto, o papel do Marketing é **gerar leads** — a conversão em venda é do comercial.",
         "papel da Creative no funil"),
    ],
    "marketing-trafego-pago-copy-anuncio": [
        ("não é o tom institucional da Creative", "não é o tom institucional da empresa", "nome da Creative"),
        ("Sem promessas que a Creative ou o cliente não podem garantir.",
         "Sem promessas que a empresa ou o cliente não podem garantir.", "nome da Creative"),
    ],
    "marketing-trafego-pago-relatorio": [
        ("para entregar ao cliente, um dos diferenciais competitivos da Creative Marketing.",
         "para entregar ao cliente (ou ao dono do negócio).",
         "posicionamento da Creative (relatório como diferencial)"),
        ("`/memoria/negocio.md` (diferenciais: relatórios semanais e mensais fazem parte do posicionamento da Creative)",
         "`/memoria/negocio.md` (diferenciais registrados)",
         "posicionamento da Creative (relatórios semanais e mensais)"),
        ("no tom direto e consultivo da Creative.", "no tom de voz registrado.", "tom de voz da Creative"),
        ("o que a Creative vai fazer no próximo período", "o que vai ser feito no próximo período", "nome da Creative"),
        ("5. Reforce, quando fizer sentido, que o papel da Creative é a geração de leads — a conversão em venda é acompanhada mas não creditada/debitada à agência.",
         "5. Se o papel registrado do Marketing for só gerar leads, reforce isso quando fizer sentido — a conversão em venda é acompanhada, mas depende do comercial de quem vende.",
         "papel da Creative no funil"),
    ],
    "marketing-social-media-design": [
        ("(identidade da própria Creative — usar quando a peça é institucional)",
         "(identidade da própria empresa — usar quando a peça é institucional)", "nome da Creative"),
        ("(considerar a identidade visual: fundo escuro + texto claro, no padrão da Creative, ou o padrão do cliente)",
         "(considerar a identidade visual registrada da marca, ou o padrão do cliente)",
         "padrão visual da Creative (fundo escuro + texto claro)"),
    ],
    "marketing-social-media-gmn-post": [
        ("não o da Creative (salvo se o post for institucional da própria Creative)",
         "não o da empresa (salvo se o post for institucional da própria empresa)", "nome da Creative"),
    ],
    "marketing-social-media-legenda": [
        ("o tom de voz da Creative (`/memoria/tom-de-voz.md`) é o tom que a Creative usa falando de si mesma. Quando a legenda é para um post do **cliente** da Creative (em qualquer nicho)",
         "o tom de voz registrado (`/memoria/tom-de-voz.md`) é o tom que a empresa usa falando de si mesma. Quando a legenda é para um post de um **cliente** atendido pela empresa (em qualquer nicho)",
         "nome e tom de voz da Creative"),
        ("- Sem promessas que a Creative não pode garantir", "- Sem promessas que a empresa não pode garantir", "nome da Creative"),
        ("- Deixar claro, quando o post for institucional da Creative, o papel da agência: geração de leads (não fechamento de venda) — ver `/memoria/tom-de-voz.md`",
         "- Quando o post for institucional da própria empresa, deixar claro o papel dela, como registrado em `/memoria/negocio.md`",
         "papel da Creative como agência de geração de leads"),
    ],
    "marketing-site-gmn-criacao-site": [
        ("ou usa a padrão da Creative?", "ou usa a padrão da empresa?", "nome da Creative"),
        ("o que a Creative vai produzir", "o que a empresa vai produzir", "nome da Creative"),
        ("(do cliente, ou padrão da Creative se institucional)", "(do cliente, ou padrão da empresa se institucional)", "nome da Creative"),
    ],
    "marketing-site-gmn-frontend": [
        ("(ou padrão da Creative, se institucional)", "(ou padrão da empresa, se institucional)", "nome da Creative"),
    ],
    "marketing-site-gmn-manutencao-site": [
        ("(CMS, desenvolvedor terceiro, editor próprio da Creative) — se a Creative não tem acesso direto,",
         "(CMS, desenvolvedor terceiro, editor próprio) — se não houver acesso direto,",
         "nome da Creative"),
    ],
    "marketing-video-criativos": [
        (", `/marketing/contexto.md` e `/marketing/video-design-base-conhecimento.md` antes de decidir.",
         " e `/marketing/contexto.md` antes de decidir.",
         "arquivo interno video-design-base-conhecimento.md"),
    ],
    "marketing-video-criativos-briefing": [
        ("(do cliente, ou da Creative se institucional)", "(do cliente, ou da empresa se institucional)", "nome da Creative"),
    ],
    "marketing-video-criativos-imagem": [
        ("(ou da Creative, se institucional)", "(ou da empresa, se institucional)", "nome da Creative"),
    ],
    "producao-tecnologia-gerente": [
        ("- Nunca publicar/colocar em produção, fazer deploy, commit/push ou liberar acesso a usuários reais sem o CEO pedir explicitamente a cada vez.\n",
         "- Nunca publicar/colocar em produção, fazer deploy, commit/push ou liberar acesso a usuários reais sem o CEO pedir explicitamente a cada vez.\n"
         "- Nunca colocar senha, token ou chave secreta em código de front-end nem em arquivos desta pasta; mudanças de banco de dados e de permissões passam pela revisão do CEO antes de aplicar.\n",
         "regra de segurança da tabela de apoio (Supabase) mantida de forma genérica"),
    ],
    "producao-tecnologia-descoberta": [
        ("(ex: \"corretores usariam isso toda semana\")", "(ex: \"os clientes usariam isso toda semana\")",
         "exemplo do nicho da Creative (corretores)"),
    ],
    "producao-tecnologia-escopo-mvp": [
        ("(\"o corretor consegue cadastrar um imóvel em menos de 2 minutos\")",
         "(\"o usuário consegue fazer um cadastro em menos de 2 minutos\")",
         "exemplo do nicho da Creative (corretor, imóvel)"),
    ],
}

# Seções inteiras que saem (cabeçalho -> motivo). Sai do cabeçalho até o próximo "## ".
SECOES_REMOVIDAS = [
    ("## Skills complementares", "seção \"Skills complementares\": citava skills de terceiros ou de plugins que não vão no produto"),
    ("## Skills de apoio", "seção \"Skills de apoio\": pacotes de terceiros (licenças, versões, datas de instalação e conectores da Creative)"),
    ("## Motion graphics por código", "seção de motion por código: Remotion, método motion-sincronizado-pdoom, licença do Remotion com data e tamanho da equipe da Creative, vidIQ, logos da Creative e do Win OS"),
]

# Trocas gerais, na ordem (depois das específicas)
GERAIS = [
    ("com a Creative Marketing", "com a empresa"),
    ("da Creative Marketing", "da empresa"),
    ("a Creative Marketing", "a empresa"),
]


def remover_secoes(texto: str, log: list) -> str:
    for cabecalho, motivo in SECOES_REMOVIDAS:
        padrao = re.compile(r"\n" + re.escape(cabecalho) + r"[^\n]*\n.*?(?=\n## |\Z)", re.S)
        if padrao.search(texto):
            texto = padrao.sub("", texto)
            log.append(motivo)
    return texto


def limpar(skill: str, texto: str) -> tuple[str, list]:
    log = []
    for antigo, novo, motivo in ESPECIFICAS.get(skill, []):
        if antigo not in texto:
            raise SystemExit(f"[{skill}] trecho não encontrado: {antigo[:80]!r}")
        texto = texto.replace(antigo, novo)
        log.append(motivo)
    texto = remover_secoes(texto, log)
    n_nome = 0
    for antigo, novo in GERAIS:
        n_nome += texto.count(antigo)
        texto = texto.replace(antigo, novo)
    if n_nome:
        log.append(f"nome \"Creative Marketing\" trocado por \"a empresa\" ({n_nome}x)")
    texto = re.sub(r"\n{3,}", "\n\n", texto).rstrip() + "\n"
    # Trava: nada da Creative pode sobrar
    for proibido in ("Creative", "vidIQ", "Win OS", "Remotion", "Supabase", "2026", "Broker", "Precifica"):
        if re.search(r"\b" + re.escape(proibido) + r"\b", texto, re.I):
            raise SystemExit(f"[{skill}] ainda contém {proibido!r}")
    # tira repetições do mesmo motivo, mantendo a ordem
    vistos, log_unico = set(), []
    for item in log:
        if item not in vistos:
            vistos.add(item)
            log_unico.append(item)
    return texto, log_unico


# --------------------------------------------------------------------------
# 2. Skill limpa -> prompt de copiar e colar
# --------------------------------------------------------------------------
CAMINHOS = [
    ("`/memoria/negocio.md`", "a seção **Negócio**"),
    ("`/memoria/tom-de-voz.md`", "a seção **Tom de voz**"),
    ("`/memoria/foco-da-semana.md`", "a seção **Foco da semana**"),
    ("`/identidade/visual.md`", "a seção **Identidade visual**"),
    ("`/marketing/contexto.md`", "a seção **Marketing**"),
    ("`/comercial/contexto.md`", "a seção **Comercial**"),
    ("`/financeiro/contexto.md`", "a seção **Financeiro**"),
    ("`/administracao/contexto.md`", "a seção **Administração**"),
    ("`/producao-tecnologia/contexto.md`", "a seção **Produção & Tecnologia**"),
]

SAIDAS = [
    # frases inteiras primeiro
    (r"Tudo que for gerado vai para `/saidas/[^`]*`\.", "Entregue tudo nesta conversa, organizado e pronto para eu copiar."),
    (r"Salvar tudo que for gerado em `/saidas/[^`]*`\.", "Entregar tudo nesta conversa, organizado e pronto para o CEO copiar."),
    (r"Salvar em `/saidas/[^`]*` \(planejamento\) ou `[^`]*` \(acompanhamento\)\.",
     "Entregue nesta conversa o roadmap (planejamento) ou o status (acompanhamento), pronto para eu copiar."),
    (r"Salvar em `/saidas/[^`]*`, com as variações", "Entregue nesta conversa, com as variações"),
    (r"Salvar em `/saidas/[^`]*`\.", "Entregue nesta conversa, pronto para eu copiar."),
    (r"Se fizer parte de uma pauta maior, atualizar o arquivo da pauta em `/saidas/[^`]*` preenchendo a coluna de legenda\.",
     "Se fizer parte de uma pauta maior, devolva também a pauta com a coluna de legenda preenchida."),
    (r"O resumo de cada entrega vai para `/saidas/[^`]*`\.", "O resumo de cada entrega fica nesta conversa."),
    (r"referenciado em `/saidas/[^`]*` \(com link/local do projeto\)", "com o link ou o local do projeto informado nesta conversa"),
    (r"salvo/referenciado em `/saidas/[^`]*` \(ou o arquivo de vídeo, se gerado nesta sessão\)",
     "entregue nesta conversa (ou o arquivo de vídeo, se a ferramenta gerar)"),
    (r",? (?:salv[oa]s?(?:/referenciad[oa]s?)?|referenciad[oa]) em `/saidas/[^`]*`", " — entregue nesta conversa"),
    (r"- Salvar em `/saidas/[^`]*`", "- Entregar o rascunho nesta conversa"),
    # menções soltas à pasta de saídas
    (r"o PRD do MVP em `/saidas/`, se existir", "o PRD do MVP, se eu já tiver colado nesta conversa"),
    (r"em `/saidas/`, o PRD, a arquitetura e o roadmap do produto", "o PRD, a arquitetura e o roadmap do produto que eu colar nesta conversa"),
    (r"o documento de descoberta do produto em `/saidas/`, se existir", "o documento de descoberta do produto, se eu já tiver colado nesta conversa"),
    (r"se existirem em `/saidas/`, o PRD e a arquitetura do produto", "o PRD e a arquitetura do produto, se eu já tiver colado nesta conversa"),
    (r"em `/saidas/`, o PRD \(critérios de sucesso\) e o último parecer de qualidade do produto",
     "o PRD (critérios de sucesso) e o último parecer de qualidade do produto que eu colar nesta conversa"),
    (r"Leia, em `/saidas/`, o PRD", "Use o PRD"),
]


def rotulo_skill(nome: str, em_tabela: bool) -> str:
    d = INFO[nome]
    return f"**{d['label']}**" if em_tabela else f"o prompt **{d['label']}**"


def trocar_nomes_de_skill(texto: str) -> str:
    nomes = "|".join(sorted((re.escape(n) for n in INFO), key=len, reverse=True))
    # "a skill `x`", "a habilidade `x`", "o funcionário `x`", "a skill orquestradora `x`" -> "o prompt **...**"
    texto = re.sub(
        r"(?:a |o )?(?:skill|habilidade|funcionário)(?: orquestradora| funcionária)? `?(" + nomes + r")`?(?![\w-])",
        lambda m: rotulo_skill(m.group(1), False), texto)
    linhas = []
    for linha in texto.split("\n"):
        em_tabela = linha.lstrip().startswith("|")
        linha = re.sub(r"`(" + nomes + r")`", lambda m: rotulo_skill(m.group(1), em_tabela), linha)
        # nomes sem crase (ex.: "isso é marketing-site-gmn-criacao-site")
        linha = re.sub(r"(?<![\w`*-])(" + nomes + r")(?![\w-])", lambda m: rotulo_skill(m.group(1), em_tabela), linha)
        linhas.append(linha)
    return "\n".join(linhas)


def resumo(texto: str) -> tuple[str, str]:
    """Descrição do frontmatter -> ("Para que serve", "Quando usar")."""
    descricao = re.search(r"^description: (.*)$", texto, re.M).group(1)
    desc = re.sub(r"Habilidade acionada pela skill orquestradora [a-z-]+(?:, [^.]*)?\.\s*", "", descricao)
    desc = re.sub(r"\s*Acionada pela skill [a-z-]+\.", "", desc)
    desc = re.sub(r"\s*Use sempre que o Squad Coordenador[^.]*\.", "", desc)
    partes = re.split(r"\s(?=Use (?:quando|sempre que|para))", desc, maxsplit=1)
    serve = partes[0].strip().replace("do CEO/Squad Coordenador", "do CEO")
    serve = re.sub(r"^Skill orquestradora .*? — ", "", serve)
    serve = serve[0].upper() + serve[1:]
    quando = partes[1].strip() if len(partes) > 1 else ""
    return sem_jargao(trocar_nomes_de_skill(serve)), ajustar_contracoes(trocar_nomes_de_skill(quando))


def ajustar_contracoes(texto: str) -> str:
    for antigo, novo in (("por o prompt", "pelo prompt"), ("Por o prompt", "Pelo prompt"),
                         ("de o prompt", "do prompt"), ("a o prompt", "ao prompt"),
                         ("em o prompt", "no prompt"), ("em a seção", "na seção"),
                         ("de a seção", "da seção"), ("por a seção", "pela seção"),
                         ("a a seção", "à seção")):
        texto = re.sub(r"\b" + antigo, novo, texto)
    return texto.replace("e, o PRD", "e o PRD")


def lista_da_pasta(pasta: str, servem: dict) -> str:
    linhas = ["## Todos os prompts desta pasta", ""]
    for skill, d in INFO.items():
        if d["pasta"] == pasta and d["num"] > 0:
            linhas.append(f"- `{d['arquivo']}` — **{d['label']}**: {servem[skill]}")
    return "\n".join(linhas)


def sem_jargao(texto: str) -> str:
    """Tira o vocabulário interno (skill funcionária, funcionário) do que o comprador lê fora do prompt."""
    for antigo, novo in (("pra skill funcionária certa", "pro prompt certo"),
                         ("a habilidade certa", "o prompt certo"),
                         ("o funcionário certo", "o prompt certo")):
        texto = texto.replace(antigo, novo)
    return texto


def primeira_frase(texto: str) -> str:
    frase = re.split(r"(?<!vs\.)(?<!ex\.)(?<=[.!?])\s", texto, maxsplit=1)[0].strip()
    frase = sem_jargao(frase)
    return frase if frase.endswith((".", "!", "?")) else frase + "."


def catalogo(servem: dict) -> str:
    linhas = []
    for _gerente, pasta, itens in GERENTES:
        linhas += ["", f"**{itens[0][1]}** · pasta `{pasta}` · {len(itens)} prompts"]
        for skill, _ in itens:
            d = INFO[skill]
            linhas.append(f"- **{d['label']}**: {primeira_frase(servem[skill])}")
    return "\n".join(linhas).strip()


def para_prompt(skill: str, texto: str, servem: dict) -> str:
    d = INFO[skill]
    corpo = re.match(r"---\n.*?\n---\n(.*)", texto, re.S).group(1)

    # Título e papel (linha "# ...")
    h1 = re.search(r"^# (.*)$", corpo, re.M).group(1)
    papel = h1.split(": ", 1)[1] if ": " in h1 else h1
    corpo = corpo.replace(f"# {h1}\n", "", 1).strip("\n")

    if skill.endswith("-gerente"):
        tipo = "gerente do setor"
        abertura = (f"Você agora é o **{papel.replace('Gerente', 'Gerente', 1)}** da minha empresa, dentro do Win OS. "
                    "Seu trabalho é entender o meu pedido e me dizer qual prompt desta pasta usar, e em que ordem.")
    elif d["num"] and skill in ("marketing-trafego-pago", "marketing-social-media", "marketing-site-gmn",
                                "marketing-video-criativos", "comercial-jornada-cliente"):
        tipo = "coordenação de área"
        abertura = (f"Você agora coordena a área de **{papel}** da minha empresa, dentro do Win OS. "
                    "Seu trabalho é entender o meu pedido e me dizer qual prompt desta área usar, e em que ordem.")
    else:
        tipo = "especialista"
        abertura = (f"Você agora é o especialista de **{papel}** da minha empresa, dentro do Win OS. "
                    "Siga o procedimento abaixo como um manual fixo, sem pular etapas.")

    serve, quando = resumo(texto)

    # Corpo: caminhos, saídas, hierarquia, nomes de skill
    corpo = corpo.replace("## Contexto obrigatório", "## Contexto que você deve usar")
    for antigo, novo in CAMINHOS:
        corpo = corpo.replace(antigo, novo)
    corpo = corpo.replace("o `contexto.md` daquele setor", "a seção daquele setor")
    corpo = corpo.replace("estrutura (`criacao-site`) → front-end (`frontend`)",
                          "estrutura (Marketing 13) → construção (Marketing 14)")
    # "esta pasta" no Claude é a pasta do Win OS; no chat vira a conversa
    corpo = re.sub(r"(?:nem em|em|de) arquivos desta pasta", "nesta conversa", corpo)
    corpo = corpo.replace("Projetos que vivem fora desta pasta", "Projetos que têm repositório próprio")
    corpo = corpo.replace("produtos que vivem fora desta pasta são construídos no repositório deles, não aqui",
                          "produtos com repositório próprio são construídos lá")
    corpo = corpo.replace("(ex: Marketing precisa do `contexto.md` preenchido pra aquele cliente)",
                          "(ex: Marketing precisa da seção **Marketing** preenchida para aquele cliente)")
    for padrao, novo in SAIDAS:
        corpo = re.sub(padrao, novo, corpo)
    corpo = re.sub(r"\*\*CEO → Squad → (.*?) \(você\) → funcionários \(skills\)\*\*",
                   r"**CEO (eu) → Nexus → \1 (você) → funcionários (os prompts desta pasta)**", corpo)
    corpo = corpo.replace("Está abaixo do Squad Coordenador na hierarquia", "Você fica abaixo do Nexus (o coordenador do Win OS) na hierarquia")
    corpo = corpo.replace("sinalize ao Squad Coordenador para acionar Marketing ou Comercial",
                          "me avise para eu usar o prompt do Gerente de Marketing ou do Gerente Comercial")
    corpo = corpo.replace("avise o Squad Coordenador em vez de executar a parte do outro setor",
                          "me avise qual Gerente do Win OS deve cuidar daquela parte, em vez de executá-la")
    corpo = corpo.replace("dentro do squad", "dentro do setor")
    corpo = corpo.replace("## Regras do squad", "## Regras da área")
    corpo = re.sub(r"\bdeste squad\b", "desta área", corpo)
    corpo = re.sub(r"\boutro squad\b", "outra área", corpo)
    corpo = trocar_nomes_de_skill(corpo)
    if skill.endswith("-gerente"):
        corpo += "\n\n" + lista_da_pasta(d["pasta"], servem)
    corpo = ajustar_contracoes(re.sub(r"\n{3,}", "\n\n", corpo).strip())

    for sobra in ("/saidas", "/memoria", "/identidade", "contexto.md", ".claude", "Squad"):
        if sobra in corpo:
            raise SystemExit(f"[{skill}] prompt ainda cita {sobra!r}")

    titulo = d["label"]
    exemplo = next(x["label"] for x in INFO.values()
                   if x["pasta"] == d["pasta"] and x["num"] > 0 and x["label"] != titulo)
    return f"""# {titulo}

**Gerente:** {d['gerente']} · **Tipo:** {tipo}
**Para que serve:** {serve}
{('**Quando usar:** ' + quando + chr(10)) if quando else ''}
**Como usar:** copie tudo o que está abaixo da linha e cole no ChatGPT, no Claude ou no Gemini, na mesma conversa em que você já colou o seu Contexto do Negócio (ou dentro de um Projeto/Gem onde ele está salvo). Veja o `00-GUIA-DE-INSTALACAO.md`.

---

**[WIN OS · {titulo.upper()}]**

{abertura}

Regras desta conversa:
- Eu sou o CEO, dono do negócio. As seções citadas abaixo (Negócio, Tom de voz, Identidade visual, Foco da semana e a seção de cada setor) estão no Contexto do Negócio que colei aqui. Se ele não estiver nesta conversa, peça que eu cole antes de continuar.
- Neste Win OS, cada "skill" ou "funcionário" citado abaixo é um prompt da pasta do Gerente. Comigo, fale sempre "prompt" (nunca "skill" ou "funcionário") e use o nome exato em negrito, como **{exemplo}**. Quando o procedimento mandar acionar outro, diga qual prompt eu devo colar aqui em seguida.
- Se faltar informação, pergunte, uma pergunta por vez. Nunca invente números, preços, datas ou dados de clientes.
- Você só rascunha e recomenda: nada é publicado, enviado, cobrado ou pago sem a minha aprovação.

{corpo}

---

Comece agora: se eu ainda não disse o que preciso, pergunte. Se já disse, confirme em uma frase o que entendeu e faça a primeira pergunta que faltar.
"""


# --------------------------------------------------------------------------
def main() -> None:
    registro = ["# Registro de limpeza — skills do Win OS v2", "",
                "Gerado por `_interno/montar_v2.py`. Uso interno: não vai para o comprador.", "",
                "Para cada skill: o que saiu ou foi trocado em relação à versão interna (`win-os/.claude/skills/`).",
                "Em todas, os caminhos internos (`/memoria`, `/saidas`, contexto por setor) continuam no bônus do Claude, porque lá a estrutura de pastas vai junto; nos prompts de copiar e colar eles viram \"seções do Contexto do Negócio\" e \"entregue nesta conversa\".", ""]
    total = 0
    limpos, logs = {}, {}
    for skill in INFO:
        original = (SRC / skill / "SKILL.md").read_text(encoding="utf-8")
        limpos[skill], logs[skill] = limpar(skill, original)
    servem = {skill: resumo(texto)[0] for skill, texto in limpos.items()}
    for gerente, pasta, itens in GERENTES:
        registro += [f"## {gerente} ({len(itens)} skills)", ""]
        for skill, _ in itens:
            limpo, log = limpos[skill], logs[skill]
            destino = BONUS_SKILLS / skill / "SKILL.md"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(limpo, encoding="utf-8")

            prompt = para_prompt(skill, limpo, servem)
            arq = V2 / pasta / INFO[skill]["arquivo"]
            arq.parent.mkdir(parents=True, exist_ok=True)
            arq.write_text(prompt, encoding="utf-8")

            registro.append(f"- **{skill}** → `{pasta}/{INFO[skill]['arquivo']}`")
            for item in (log or ["nada a limpar além do padrão"]):
                registro.append(f"  - {item}")
            total += 1
        registro.append("")
    LOG.write_text("\n".join(registro) + "\n", encoding="utf-8")
    nexus = MODELO_NEXUS.read_text(encoding="utf-8")
    nexus = nexus.replace("{{TOTAL}}", str(total)).replace("{{CATALOGO}}", catalogo(servem))
    if "{{" in nexus:
        raise SystemExit("modelo do Nexus com marcador sem preencher")
    (V2 / "00-INICIAR-NEXUS.md").write_text(nexus, encoding="utf-8")
    print(f"{total} skills limpas e {total} prompts gerados.")


if __name__ == "__main__":
    main()
