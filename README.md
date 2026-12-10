# career-partner

**A critical career partner skill for Claude that turns the job postings you analyze into your study plan.**

🇧🇷 [Leia em português](README.pt-BR.md)

![How career-partner works](docs/career-partner-architecture.png)

> Interactive version: open [`docs/career-partner-architecture.html`](docs/career-partner-architecture.html) in a browser.

## The idea

**Job postings are the curriculum for your move.** Each posting lists requirements. Added together, they show what your target market actually asks for. Your study plan should come from that sum, not from trends, and everything you study should turn into evidence you can show.

## What it does

| You say | The skill does |
|---|---|
| "I want to change jobs / countries" | Short interview (reads your CV first), builds your profile and proposes 2–4 career paths with trade-offs |
| Paste a job link, text or PDF | Finds the same job across sites (careers page, ATS, job boards) to fill gaps such as salary; scores fit per career track, readiness 0–5, contract type and pay; gives a verdict and questions for the recruiter |
| "How much do I need to earn in Lisbon?" / "I got this offer" | Maps the cost of living in the job's city for your household, computes the minimum and comfortable pay, compares the offer in net monthly terms against what you earn today |
| "What should I study?" | Aggregates the requirements of every job you analyzed and builds a plan around the gaps that repeat most |
| "I finished course X" | Separates what you learned from what you built, logs the evidence, and updates readiness for the jobs that asked for it |

Fixed rules: no number without a source and date, a course alone never counts as readiness, and it never credits you with work you did not do.

## Language

The skill is written in English but **works in any language**: it replies in the language you write in and keeps your records in that language.

## Install

**Claude.ai:** download `career-partner.zip` from [Releases](../../releases) (or zip the `career-partner/` folder) and upload it in Settings > Capabilities > Skills.

**Claude Code:** copy the `career-partner/` folder to `~/.claude/skills/`.

Requires web search (job postings, salaries, exchange rates, taxes and cost of living change often).

## Getting started

In a new conversation: "I want to plan my job change", or just paste a job posting. The skill asks for your CV or LinkedIn and only asks what is missing.

Your data lives in a `career/` folder created on first use (profile, jobs, competencies, plan, evidence). That folder is yours and is not part of this repository.

## Structure

```
career-partner/
├── SKILL.md                 core: role, thesis, rules, routing
├── references/              loaded only when that flow is used
│   ├── profile-interview.md
│   ├── job-analysis.md
│   ├── cost-of-living.md
│   └── study-evidence.md
└── assets/                  templates copied into career/
docs/                        architecture diagram (PNG, HTML, Archify spec)
```

## Limitations

- Taxes and cost of living are simplified simulations (±5%). Validate with an official simulator or an accountant before negotiating.
- It does not write CVs, cover letters or social posts, and it does not give labor or legal advice.

## Credits

- Skill created by **Daniel Frangetto** · [github.com/Dan-Lay](https://github.com/Dan-Lay)
- Diagram made with [Archify](https://github.com/tt-a1i/archify)

License: MIT.
