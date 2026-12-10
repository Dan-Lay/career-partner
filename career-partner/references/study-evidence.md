# D. Gaps → study plan · E. Evidence

## Competencies (fed by the jobs)

`career/competencies.csv` (template in `assets/`) is the memory of what the target market asks for. Each job analyzed adds or updates rows:

- Normalize the competency name (e.g. "stakeholder management" and "gestão de stakeholders" = one row; name it in the person's language).
- Record: jobs asking for it, how many, where it is required, type (`knowledge | tool | experience | domain | language | credential`), current evidence and status (`covered | partial | gap`).
- `jobs_asking` and `required_in` = lists of `job_id` separated by `;`. P1 is read from `job_tracker.csv` (`priority`). `evidence` = `evidence_id` from `evidence.md`, or empty.
- Status from the person's best fit to the requirement: 4–5 `covered`, 2–3.5 `partial`, 0–1.5 `gap`.
- Archived or closed jobs still count.

## D. Gaps → study plan

1. Read `competencies.csv`. **Qualified gap** = status `gap` or `partial` and (asked for by ≥2 jobs in the profile's tracks, in any status, including closed or archived, **or** required in a P1 job).
2. Order by: required in P1 > number of jobs > type (experience and knowledge before credential).
3. For each qualified gap:
   - `knowledge | tool | domain | language` → **study module**: resource (course, book, docs), hours, target date and **the artifact it will produce** (what will be built and published to become evidence).
   - `experience` → **action**: at the current job (take on a project, ask for scope) or a realistic personal project. A course does not close an experience gap.
   - `credential` → only if it shows up as required; otherwise it stays a nice-to-have.
4. Write `study_plan.md`: module sequence, status, the profile's hours per week, target date for each. Check course length, price and content on the official page.
5. Prefer artifacts that add up into one **capstone project** tied to the main track: stronger as a portfolio than loose pieces.
6. Review the sequence at the end of each module and when the tracker has 5 more jobs than the plan's "Jobs at last review" field: a competency may have risen or fallen. Update that field at each review.

A gap asked for by a single non-P1 job stays in the backlog, with no module.

Done when every qualified gap has a module or action with a target date, and the reply says what changed in the plan.

## E. Completion → evidence

Trigger: the person says (or the context shows) they finished a course, certification or project milestone.

1. Ask what was built or tested, if unclear.
2. Record in `evidence.md` with a new `evidence_id` (EV-001, EV-002…), in three columns: **concept** (what they learned) × **practice** (what they built/tested) × **public evidence** (link).
3. Update:
   - `study_plan.md`: module finished.
   - `competencies.csv`: `evidence` = `evidence_id`; status rises only with documented practice (`gap` → `partial`, `partial` → `covered`). Concept alone → status does not change.
   - `analyses/*` and `job_tracker.csv`: for jobs whose `job_id` is in `jobs_asking`, update the requirement's fit (section 2 of the analysis), recompute readiness and score, and reapply the verdict. Concept alone → fit and readiness do not change (rule 1).
4. If only concept, say which artifact would change readiness and suggest a deadline.
5. Suggest a CV or LinkedIn update when there is real new evidence.

Done when `evidence.md`, `study_plan.md`, `competencies.csv` and the tracker agree.
