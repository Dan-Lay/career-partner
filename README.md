# career-partner

**A critical career partner skill for AI assistants that turns the job postings you analyze into your study plan.**

It follows the open Agent Skills format, so it works with any assistant that reads skills (Claude, Codex, ChatGPT, Gemini CLI, Antigravity and others).

> ⚠️ **Tested only with Claude** (Claude.ai, Claude Desktop and Claude Code). It should work elsewhere, but it has not been tested there yet. Feedback and issues are welcome.

🇧🇷 [Leia em português](README.pt-BR.md)

![How career-partner works](docs/career-partner-architecture.gif)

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

career-partner follows the open Agent Skills format (a folder with `SKILL.md`), so the same folder works in every tool below. It needs **web search** enabled (job postings, salaries, exchange rates, taxes and cost of living change often).

### Fastest: GitHub CLI (any agent)

With [GitHub CLI](https://cli.github.com) installed, one command per tool:

```bash
gh skill install Dan-Lay/career-partner career-partner --agent claude-code --scope user
gh skill install Dan-Lay/career-partner career-partner --agent codex       --scope user
gh skill install Dan-Lay/career-partner career-partner --agent gemini-cli  --scope user
gh skill install Dan-Lay/career-partner career-partner --agent antigravity --scope user
```

### Manual install (copy the folder)

First get the files:

```bash
git clone --depth 1 https://github.com/Dan-Lay/career-partner.git /tmp/career-partner
```

| Tool | Command (macOS / Linux) | Skill folder |
|---|---|---|
| **Claude Code** | `mkdir -p ~/.claude/skills && cp -r /tmp/career-partner/career-partner ~/.claude/skills/` | `~/.claude/skills/` (or `.claude/skills/` in a project) |
| **Codex CLI** (OpenAI) | `mkdir -p ~/.agents/skills && cp -r /tmp/career-partner/career-partner ~/.agents/skills/` | `~/.agents/skills/` (or `.agents/skills/` in a repo) |
| **Gemini CLI** | `mkdir -p ~/.gemini/skills && cp -r /tmp/career-partner/career-partner ~/.gemini/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| **Antigravity** (Google) | `mkdir -p ~/.gemini/config/skills && cp -r /tmp/career-partner/career-partner ~/.gemini/config/skills/` | `~/.gemini/config/skills/` (or `.agents/skills/` in a workspace) |

On Windows (PowerShell), replace `~` with `$HOME` and use `Copy-Item -Recurse`.

### Chat apps (upload the zip)

Download `career-partner.zip` from [Releases](../../releases).

- **Claude.ai and Claude Desktop:** Settings > Capabilities > Skills > Upload skill, and select the zip. Code execution must be on.
- **ChatGPT:** skills are in beta on Business, Enterprise and Edu workspaces, and a workspace owner must turn them on. Upload the zip from the Skills page. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

After installing, open a new conversation (or restart the CLI) so the skill is loaded.

## How to activate

No command is required: the skill **activates on its own** when you talk about changing jobs, paste a job posting, ask about an offer or salary in a city, ask what to study, or say you finished a course.

To call it explicitly:

| Tool | How |
|---|---|
| Claude Code, Claude.ai, Claude Desktop | `/career-partner` |
| Codex CLI | `$career-partner` |
| ChatGPT, Gemini CLI, Antigravity | Ask by name: "Use the career-partner skill to analyze this job: [link]" |

## Getting started

In a new conversation: "I want to plan my job change", or just paste a job posting. The skill asks for your CV or LinkedIn and only asks what is missing.

Your data lives in a `career/` folder created on first use (profile, jobs, competencies, plan, evidence). That folder is yours and is not part of this repository.

## Example output

What does the skill deliver? See [`examples/`](examples/README.md): the full `career/` folder for a **fictional** person after three weeks of use. All data is simulated.

It contains a profile, two job analyses, a cost-of-living map, the tracker, competencies, the study plan and the evidence log. It also shows the loop: two jobs asked for dbt, the person built a dbt project, and one job moved from *selective P2* to **apply now P1**.

| File | What you get |
|---|---|
| [`profile.md`](examples/career/profile.md) | goal, tracks, current pay, markets, evidence |
| [`analyses/…northwind…`](examples/career/analyses/2026-11-24_northwind_analytics-engineer.md) | verdict, requirements with fit, score per track, readiness, pay vs city, gaps, recruiter questions |
| [`market/cost_of_living_amsterdam-netherlands.md`](examples/career/market/cost_of_living_amsterdam-netherlands.md) | lean/high monthly spend, minimum and comfortable gross and net |
| [`competencies.csv`](examples/career/competencies.csv) | what the jobs ask for, added up across all jobs |
| [`study_plan.md`](examples/career/study_plan.md) | modules born from the gaps, each with an artifact |
| [`evidence.md`](examples/career/evidence.md) | concept × practice × public link |
| [`job_tracker.csv`](examples/career/job_tracker.csv) | one row per job |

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
docs/                        architecture diagram (GIF, PNG, HTML, Archify spec)
examples/                    simulated example of a full career/ folder
```

## Limitations

- Taxes and cost of living are simplified simulations (±5%). Validate with an official simulator or an accountant before negotiating.
- It does not write CVs, cover letters or social posts, and it does not give labor or legal advice.

## Credits

- Skill created by **Daniel Frangetto** · [github.com/Dan-Lay](https://github.com/Dan-Lay)
- Diagram made with [Archify](https://github.com/tt-a1i/archify)

License: MIT.
