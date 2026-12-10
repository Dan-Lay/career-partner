# B. Job analysis

Template: `assets/job_analysis.md` → save to `career/analyses/YYYY-MM-DD_company_role.md`.

## Steps

1. **Source.** Read what the person sent and run the **job search** (below) whenever salary, requirements or status are missing. Status: `open_verified | open_unverified | closed | pending`, with check date.
2. **Requirements.** List each requirement, mark required or nice-to-have, match against the profile's evidence and give fit 0–5.
3. **Contract and salary.** Required type: `employee_local | contractor | EOR | local_expat | intragroup_transfer | unknown` (map to the local term; e.g. Brazil CLT = employee_local, PJ = contractor; US W-2 = employee_local, 1099 = contractor). Salary: amount, currency, period, type (`base | package | estimate`), source, confidence. No data → null.
4. **Cost of living.** Run flow C for the job's city (or reuse the map if under 6 months old). For remote jobs, use the city where the person will live. With a salary given, convert to equivalent net monthly pay and compare with the city's net minimum.
5. **Score per track** (table below) and **readiness 0–5**. Readiness = average fit across requirements (required ones weigh 2), with at most ±0.5 adjustment by judgment, stated.
6. **Competencies.** Each requirement becomes a row in `competencies.csv` (see `study-evidence.md`): if the competency already exists, add the job, do not duplicate.
7. **Tracker.** Update `job_tracker.csv`.
8. **Reply**, verdict at the top: decision, priority, 3 biggest gaps, whether any gap changes the study plan, next action with deadline, and questions for the recruiter (always salary range and breakdown if transparency ≤ 3).

## Job search

The same job is often posted in several places, each showing part of it. Search the web for company + role + city (and job ID, if any) on:

- the employer's careers site and its applicant tracking system (Greenhouse, Lever, Workday, SmartRecruiters, Gupy etc.);
- aggregators and job boards (Indeed, Glassdoor, local sites);
- reposts in jurisdictions with pay-transparency laws, which often show the range the original post omits.

**Same job** = same company, same role (or a clear equivalent), same city or work model, and compatible dates; a matching ID confirms it. When in doubt, treat it as a different job and say so.

For each field, record where it came from:
- **Status and requirements:** prefer the employer or its applicant tracking system; aggregator only if there is no other source, and status becomes `open_unverified`.
- **Salary:** any source for the same job. Range published by the employer on any site = transparency 4–5; range estimated by the board (Glassdoor, Indeed) = estimate, transparency 2; market range for a similar role = transparency 3, never recorded as the job's salary.
- Conflicting sources: show both with dates and use the more official one.

Done when every field of the analysis has a source and date, or is null after the search.

## Score per track

One 0–100 score for each track in the profile. Each criterion 0–5 (half points ok). `Points = (score ÷ 5) × weight`. The person may adjust weights in the profile.

| Criterion | Weight | Measures |
|---|---:|---|
| Track alignment | 15% | How much the role belongs to the track |
| Proven experience | 15% | How much real experience is usable from day 1 |
| Study plan synergy | 15% | How much the job uses what is being studied (no plan: 0, note `no plan`) |
| Hands-on exposure to the target theme | 15% | Real access to build, run or decide in the track's theme |
| Readiness | 15% | The readiness 0–5 below |
| Career development | 10% | Durable skills, mentoring, future options |
| Pay transparency | 10% | Scale below |
| Location and viability | 5% | Work model, visa, relocation, cost of living vs offer |

Criterion scale: 5 directly demonstrated · 4 strong, little adaptation · 3 moderate, relevant gap · 2 limited, not demonstrated · 1 very low, key requirement missing · 0 absent, blocked or not assessable.

Score reading: 85+ invest actively · 75–84 priority · 65–74 selective · 50–64 conditional · <50 low investment. Measures fit, not chance of an offer.

**Readiness 0–5:** 4.5+ strong evidence · 3.5–4.4 competitive · 2.5–3.4 mixed · 1.5–2.4 stretch · <1.5 very low (screening barrier). Not a probability of being hired.

**Pay transparency:** 5 official range with clear base and currency · 4 official range or recruiter, components to confirm · 3 reliable market reference · 2 aggregator only · 1 "competitive" · 0 ambiguity on currency, contract or job.

## Default verdict

Uses the highest score across tracks. Adjustable in the profile.

| Condition | Verdict | Priority |
|---|---|---|
| ≥75 and readiness ≥3.5 | apply now | P1 |
| ≥65 and readiness 2.5–3.4 | selective | P2 |
| ≥75 and readiness <2.5 | develop and return | P2/P3 |
| <50, confirmed equivalent net monthly pay below the city minimum, or immigration/contract block | archive | — |

Otherwise: judge and justify in 1 line. An archived job still counts in `competencies.csv`: it still tells what the market asks for.
