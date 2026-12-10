# career-partner

**Skill para Claude que funciona como parceiro crítico de carreira e transforma as vagas que você analisa no seu plano de estudos.**

🇺🇸 [Read in English](README.md)

![Como a career-partner funciona](docs/career-partner-architecture.png)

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

**Claude.ai:** baixe `career-partner.zip` em [Releases](../../releases) (ou compacte a pasta `career-partner/`) e envie em Configurações > Capacidades > Skills.

**Claude Code:** copie a pasta `career-partner/` para `~/.claude/skills/`.

Requer busca web habilitada.

## Como começar

Em uma conversa nova: "Quero planejar minha mudança de emprego", ou cole uma vaga. A skill pede seu CV ou LinkedIn e pergunta só o que faltar.

Seus dados ficam numa pasta `career/` criada no primeiro uso. Essa pasta é sua e não faz parte deste repositório.

## Limitações

- Impostos e custo de vida são simulações simplificadas (±5%). Valide com simulador oficial ou contador antes de negociar.
- Não escreve CV, carta ou post, e não responde dúvidas trabalhistas ou jurídicas.

## Créditos

- Skill criada por **Daniel Frangetto** · [github.com/Dan-Lay](https://github.com/Dan-Lay)
- Diagrama feito com [Archify](https://github.com/tt-a1i/archify)

Licença: MIT.
