# career-partner

**Skill para assistentes de IA que funciona como parceiro crítico de carreira e transforma as vagas que você analisa no seu plano de estudos.**

Segue o formato aberto Agent Skills, então funciona em qualquer assistente que leia skills (Claude, Codex, ChatGPT, Gemini CLI, Antigravity e outros).

> ⚠️ **Testada somente no Claude** (Claude.ai, Claude Desktop e Claude Code). Deve funcionar nos demais, mas ainda não foi testada neles. Feedback e issues são bem-vindos.

🇺🇸 [Read in English](README.md)

![Como a career-partner funciona](docs/career-partner-architecture.gif)

> Versão interativa: abra [`docs/career-partner-architecture.html`](docs/career-partner-architecture.html) no navegador.

## A ideia

**As vagas são o currículo da sua mudança.** Cada vaga traz requisitos; somados, eles mostram o que o mercado que você quer realmente pede. O plano de estudos nasce dessa soma, não de tendência, e tudo que você estudar precisa virar evidência concreta.

## O que faz

| Você diz | A skill faz |
|---|---|
| "Quero mudar de emprego / de país" | Entrevista curta (lê seu CV primeiro), monta seu perfil e propõe 2–4 caminhos com prós e riscos |
| Cola link, texto ou PDF de vaga | Procura a mesma vaga em vários sites (carreiras, sistema de recrutamento, portais) para achar o que falta, como a faixa salarial; nota de aderência por trilha, prontidão 0–5, contratação e salário; veredito e perguntas para o recrutador |
| "Quanto preciso ganhar em Lisboa?" / "Recebi esta oferta" | Mapeia o custo de vida da cidade da vaga para a sua família, calcula o mínimo e o confortável e compara a oferta em líquido mensal com o que você ganha hoje |
| "O que devo estudar?" | Soma os requisitos de todas as vagas analisadas e monta o plano com os gaps que mais se repetem |
| "Terminei o curso X" | Separa o que você aprendeu do que construiu, registra a evidência e atualiza a prontidão das vagas que pediam aquilo |

Regras fixas: nenhum número sem fonte e data, curso sozinho não conta como prontidão, e nunca atribui a você trabalho que não foi seu.

## Idioma

A skill é escrita em inglês, mas **funciona em qualquer idioma**: responde na língua em que você escreve e mantém seus registros nessa língua.

## Instalação

A career-partner segue o formato aberto Agent Skills (uma pasta com `SKILL.md`), então a mesma pasta funciona em todas as ferramentas abaixo. Precisa de **busca web** habilitada.

### Mais rápido: GitHub CLI (qualquer agente)

Com o [GitHub CLI](https://cli.github.com) instalado, um comando por ferramenta:

```bash
gh skill install Dan-Lay/career-partner career-partner --agent claude-code --scope user
gh skill install Dan-Lay/career-partner career-partner --agent codex       --scope user
gh skill install Dan-Lay/career-partner career-partner --agent gemini-cli  --scope user
gh skill install Dan-Lay/career-partner career-partner --agent antigravity --scope user
```

### Manual (copiar a pasta)

Primeiro baixe os arquivos:

```bash
git clone --depth 1 https://github.com/Dan-Lay/career-partner.git /tmp/career-partner
```

| Ferramenta | Comando (macOS / Linux) | Pasta da skill |
|---|---|---|
| **Claude Code** | `mkdir -p ~/.claude/skills && cp -r /tmp/career-partner/career-partner ~/.claude/skills/` | `~/.claude/skills/` (ou `.claude/skills/` no projeto) |
| **Codex CLI** (OpenAI) | `mkdir -p ~/.agents/skills && cp -r /tmp/career-partner/career-partner ~/.agents/skills/` | `~/.agents/skills/` (ou `.agents/skills/` no repo) |
| **Gemini CLI** | `mkdir -p ~/.gemini/skills && cp -r /tmp/career-partner/career-partner ~/.gemini/skills/` | `~/.gemini/skills/` ou `~/.agents/skills/` |
| **Antigravity** (Google) | `mkdir -p ~/.gemini/config/skills && cp -r /tmp/career-partner/career-partner ~/.gemini/config/skills/` | `~/.gemini/config/skills/` (ou `.agents/skills/` no workspace) |

No Windows (PowerShell), troque `~` por `$HOME` e use `Copy-Item -Recurse`.

### Apps de chat (enviar o zip)

Baixe `career-partner.zip` em [Releases](../../releases).

- **Claude.ai e Claude Desktop:** Configurações > Capacidades > Skills > Enviar skill, e escolha o zip. A execução de código precisa estar ligada.
- **ChatGPT:** skills estão em beta nos planos Business, Enterprise e Edu, e o dono do workspace precisa ativá-las. Envie o zip pela página de Skills. Veja [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

Depois de instalar, abra uma conversa nova (ou reinicie a CLI) para a skill ser carregada.

## Como ativar

Não precisa de comando: a skill **ativa sozinha** quando você fala em mudar de emprego, cola uma vaga, pergunta sobre oferta ou salário numa cidade, pergunta o que estudar ou diz que terminou um curso.

Para chamar explicitamente:

| Ferramenta | Como |
|---|---|
| Claude Code, Claude.ai, Claude Desktop | `/career-partner` |
| Codex CLI | `$career-partner` |
| ChatGPT, Gemini CLI, Antigravity | Peça pelo nome: "Use a skill career-partner para analisar esta vaga: [link]" |

## Como começar

Em uma conversa nova: "Quero planejar minha mudança de emprego", ou cole uma vaga. A skill pede seu CV ou LinkedIn e pergunta só o que faltar.

Seus dados ficam numa pasta `career/` criada no primeiro uso. Essa pasta é sua e não faz parte deste repositório.

## Exemplo de entrega

O que a skill entrega? Veja [`examples/`](examples/README.md): a pasta `career/` completa de uma pessoa **fictícia** depois de três semanas de uso. Todos os dados são simulados, e os arquivos estão em inglês porque a pessoa do exemplo conversou em inglês. Para quem escreve em português, o conteúdo sai em português.

A pasta traz perfil, duas análises de vaga, mapa de custo de vida, tracker, competências, plano de estudos e registro de evidências. Ela também mostra o ciclo completo: duas vagas pediam dbt, a pessoa construiu um projeto em dbt e uma das vagas passou de *seletiva P2* para **candidatar agora P1**.

| Arquivo | O que mostra |
|---|---|
| [`profile.md`](examples/career/profile.md) | objetivo, trilhas, remuneração atual, mercados, evidências |
| [`analyses/…northwind…`](examples/career/analyses/2026-11-24_northwind_analytics-engineer.md) | veredito, requisitos com aderência, nota por trilha, prontidão, salário vs cidade, gaps, perguntas ao recrutador |
| [`market/cost_of_living_amsterdam-netherlands.md`](examples/career/market/cost_of_living_amsterdam-netherlands.md) | gasto mensal enxuto/alto, mínimo e confortável em bruto e líquido |
| [`competencies.csv`](examples/career/competencies.csv) | o que as vagas pedem, somado entre todas |
| [`study_plan.md`](examples/career/study_plan.md) | módulos nascidos dos gaps, cada um com um artefato |
| [`evidence.md`](examples/career/evidence.md) | conceito × prática × link público |
| [`job_tracker.csv`](examples/career/job_tracker.csv) | uma linha por vaga |

## Limitações

- Impostos e custo de vida são simulações simplificadas (±5%). Valide com simulador oficial ou contador antes de negociar.
- Não escreve CV, carta ou post, e não responde dúvidas trabalhistas ou jurídicas.

## Créditos

- Skill criada por **Daniel Frangetto** · [github.com/Dan-Lay](https://github.com/Dan-Lay)
- Diagrama feito com [Archify](https://github.com/tt-a1i/archify)

Licença: MIT.
