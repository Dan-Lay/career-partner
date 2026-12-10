# Example output: what the skill delivers

> **Everything here is simulated.** Jordan Lee, Northwind Logistics, Fabrikam Health, the links and every figure (salaries, taxes, prices, exchange rate) are fictional. They only show the format. Real use fills each number from a source with a date.

This is the `career/` folder the skill builds for one fictional person after about three weeks of use.

## The person

Jordan Lee is a Senior Data Analyst in Porto (EUR 42k/yr, simulated) and wants to move to **Analytics Engineering** in Amsterdam by September 2027.

## What happened, step by step

| Date | Jordan said | Flow | File created or updated |
|---|---|---|---|
| 2026-11-20 | "I want to plan my job change" + CV | A. Profile | [`profile.md`](career/profile.md) |
| 2026-11-24 | pasted the Northwind job link | B. Job + C. Cost of living | [`analyses/…northwind…`](career/analyses/2026-11-24_northwind_analytics-engineer.md), [`market/cost_of_living_amsterdam-netherlands.md`](career/market/cost_of_living_amsterdam-netherlands.md), [`job_tracker.csv`](career/job_tracker.csv), [`competencies.csv`](career/competencies.csv) |
| 2026-11-27 | pasted the Fabrikam job (no salary on LinkedIn) | B. Job (web search found a job board estimate; Amsterdam map reused) | [`analyses/…fabrikam…`](career/analyses/2026-11-27_fabrikam_senior-analytics-engineer.md), tracker, competencies |
| 2026-11-28 | "What should I study?" | D. Gaps → plan | [`study_plan.md`](career/study_plan.md) |
| 2026-12-05 | "I finished dbt Fundamentals and built a project" | E. Evidence | [`evidence.md`](career/evidence.md), plan, competencies, both analyses, tracker |

## The loop in one picture

1. **Jobs → competencies.** Both jobs require dbt, dimensional modeling, Python and Git/CI, so these became *qualified gaps* (asked by ≥2 jobs).
2. **Competencies → plan.** Three modules, each one producing an artifact.
3. **Plan → evidence.** Jordan built a dbt project with tests and CI (EV-001). The course alone would not have counted (rule 1).
4. **Evidence → jobs.** Readiness for Northwind went from 3.3 to 3.6 and the score from 68 to 81. The verdict changed from *selective P2* to **apply now P1**.

## Sample reply in the chat (after EV-001)

> **Northwind Logistics: apply now, P1** (was selective P2).
>
> - Readiness 3.3 → **3.6**. dbt went from fit 2 to 3.5 and Git/CI from 2.5 to 3, both from EV-001 (built and tested, with a public repo).
> - Score, Analytics Engineering track: 68 → **81**. The study plan now feeds this role.
> - Pay: EUR 62–74k base (employer site) ≈ EUR 3,640–4,170 net/month, between the Amsterdam minimum (3,280) and comfortable (5,789). Simulated, ±5%.
> - 3 biggest gaps: dimensional modeling (Module 2, 15 Jan), Python with tests (Module 3, 28 Feb), formal time as analytics engineer (cannot be closed by study).
> - Next action: apply by **15 Dec** with the capstone link.
> - Ask the recruiter: the band for this level, and whether the range includes the holiday allowance; the relocation package.
>
> Fabrikam stays **selective P2**: readiness 2.7, salary only estimated. Airflow is asked by 1 job only, so it stays in the backlog.

## Files

```
career/
├── profile.md
├── job_tracker.csv
├── competencies.csv
├── study_plan.md
├── evidence.md
├── analyses/
│   ├── 2026-11-24_northwind_analytics-engineer.md
│   └── 2026-11-27_fabrikam_senior-analytics-engineer.md
└── market/
    └── cost_of_living_amsterdam-netherlands.md
```
