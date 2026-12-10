# Organograma do Win OS

5 Gerentes e 48 skills: 5 gerentes, 5 coordenações de área e 38 especialistas. Todas ficam em `.claude/skills/<nome>/SKILL.md`. Entre colchetes, o prompt equivalente na versão de copiar e colar.

```
CEO (dono do negócio — ver /memoria/negocio.md)
│
└── NEXUS — SQUAD COORDENADOR  [coordenador/papel.md · 00-INICIAR-NEXUS]
    │  (direciona o pedido do CEO ao Gerente certo quando o setor não é indicado)
    │
    ├── GERENTE DE MARKETING  → marketing-gerente  [Marketing 00]
    │   │
    │   ├── Tráfego Pago  → marketing-trafego-pago  [Marketing 01]
    │   │   ├── marketing-trafego-pago-estrutura-campanha  [Marketing 02]
    │   │   ├── marketing-trafego-pago-copy-anuncio  [Marketing 03]
    │   │   ├── marketing-trafego-pago-otimizacao  [Marketing 04]
    │   │   └── marketing-trafego-pago-relatorio  [Marketing 05]
    │   │
    │   ├── Social Media  → marketing-social-media  [Marketing 06]
    │   │   ├── marketing-social-media-pesquisa-conteudo  [Marketing 07]
    │   │   ├── marketing-social-media-pauta  [Marketing 08]
    │   │   ├── marketing-social-media-design  [Marketing 09]
    │   │   ├── marketing-social-media-legenda  [Marketing 10]
    │   │   └── marketing-social-media-gmn-post  [Marketing 11]
    │   │
    │   ├── Site e Google Meu Negócio  → marketing-site-gmn  [Marketing 12]
    │   │   ├── marketing-site-gmn-criacao-site  [Marketing 13]
    │   │   ├── marketing-site-gmn-frontend  [Marketing 14]
    │   │   ├── marketing-site-gmn-manutencao-site  [Marketing 15]
    │   │   ├── marketing-site-gmn-perfil-gmn  [Marketing 16]
    │   │   └── marketing-site-gmn-otimizacao-gmn  [Marketing 17]
    │   │
    │   └── Vídeo e Criativos  → marketing-video-criativos  [Marketing 18]
    │       ├── marketing-video-criativos-briefing  [Marketing 19]
    │       ├── marketing-video-criativos-video  [Marketing 20]
    │       ├── marketing-video-criativos-imagem  [Marketing 21]
    │       └── marketing-video-criativos-adaptacao-trafego  [Marketing 22]
    │
    ├── GERENTE COMERCIAL  → comercial-gerente  [Comercial 00]
    │   │
    │   └── Jornada do Cliente  → comercial-jornada-cliente  [Comercial 01]
    │       ├── comercial-jornada-cliente-prospeccao  [Comercial 02]
    │       ├── comercial-jornada-cliente-qualificacao  [Comercial 03]
    │       ├── comercial-jornada-cliente-proposta  [Comercial 04]
    │       ├── comercial-jornada-cliente-onboarding  [Comercial 05]
    │       └── comercial-jornada-cliente-retencao  [Comercial 06]
    │
    ├── GERENTE FINANCEIRO  → financeiro-gerente  [Financeiro 00]
    │   ├── financeiro-fluxo-caixa  [Financeiro 01]
    │   ├── financeiro-precificacao  [Financeiro 02]
    │   ├── financeiro-relatorio  [Financeiro 03]
    │   └── financeiro-cobranca  [Financeiro 04]
    │
    ├── GERENTE DE ADMINISTRAÇÃO  → administracao-gerente  [Administração 00]
    │   ├── administracao-documentos  [Administração 01]
    │   ├── administracao-processos  [Administração 02]
    │   ├── administracao-comunicacao-interna  [Administração 03]
    │   └── administracao-logistica-eventos  [Administração 04]
    │
    └── GERENTE DE PRODUÇÃO & TECNOLOGIA  → producao-tecnologia-gerente  [Produção & Tecnologia 00]
        ├── producao-tecnologia-descoberta  [Produção & Tecnologia 01]
        ├── producao-tecnologia-escopo-mvp  [Produção & Tecnologia 02]
        ├── producao-tecnologia-arquitetura  [Produção & Tecnologia 03]
        ├── producao-tecnologia-planejamento  [Produção & Tecnologia 04]
        ├── producao-tecnologia-desenvolvimento  [Produção & Tecnologia 05]
        ├── producao-tecnologia-qualidade  [Produção & Tecnologia 06]
        └── producao-tecnologia-lancamento  [Produção & Tecnologia 07]
```

## Contagem

| Gerente | Skills | Composição |
|---|---|---|
| Marketing | 23 | gerente + 4 coordenações (Tráfego Pago, Social Media, Site e Google, Vídeo e Criativos) + 18 especialistas |
| Comercial | 7 | gerente + 1 coordenação (Jornada do Cliente) + 5 especialistas |
| Financeiro | 5 | gerente + 4 especialistas |
| Administração | 5 | gerente + 4 especialistas |
| Produção & Tecnologia | 8 | gerente + 7 especialistas |
| **Total** | **48** | 5 gerentes + 5 coordenações + 38 especialistas |
