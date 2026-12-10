# C. Cost of living in the job's location and offer comparison

Trigger: every job in a city with no map (or a map older than 6 months), every offer received and every "how much do I need to earn in X?". Template: `assets/cost_of_living_city.md` → `career/market/cost_of_living_<city>-<country>.md`. The map is reused by every job in the same city.

Needs block 4 of the profile (household, minimum savings, non-negotiables). If missing, ask now; if the person does not answer, use "1 adult, no dependents" as a stated assumption.

## City map

Two monthly spend columns for the profile's household, each row with source and date:

| Item | Lean | High |
|---|---:|---:|
| Housing (size fit for the household) | cheapest reasonable neighborhood | central neighborhood |
| Utilities (power, water, gas, internet, phones) | | |
| Groceries and household | | |
| School/childcare (if children) | public or cheapest viable | private |
| Transport | public transport | car |
| Health (insurance/plan) | | |
| Leisure and contingencies | | |
| **Total** | | |

Then:

- **Minimum** = lean spend + the profile's minimum savings → annual gross that yields that net after local taxes and contributions. Also store the **minimum net monthly**: contractor/EOR offers are compared against it, never against gross.
- **Comfortable** = high spend × 1.10 (contingencies and one yearly trip home) + savings of 20% of net.
- Gross = annual base (sum of 12, 13 or 14 payments depending on the country). Bonus on a new offer = 0 until confirmed.
- **Taxes:** simplified simulation (±5%). State the tax assumption: who earns, number of dependents, regime (include expat regimes where applicable). Recommend validating with an official simulator or accountant before negotiating.
- **Viability:** visa, language and job market for the partner, when relevant.
- Exchange rate of the day, with source, for the profile's reference currencies.

Short output: minimum and comfortable in local currency and reference currencies, and whether the job or offer falls below the minimum, between minimum and comfortable, or above.

## Current pay (comparison base)

Compute once and store in the profile: equivalent net monthly pay on 3 bases (total package / base + variable / base only). Current variable pay is a stated assumption. Employer-paid benefits (e.g. health) count at replacement cost.

## Offer comparison

Always in equivalent net monthly pay, never gross against gross.

- **employee_local / EOR:** net of taxes + cash benefits + employer-paid funds + extra payments and paid leave, all ÷ 12.
- **contractor:** gross × exchange rate − FX spread/fees − company taxes − accountant − mandatory minimum contribution − private health − unpaid leave (×11/12) − no funds or extra payments. Compute the **break-even** with current pay; **acceptance floor** = break-even tested with a 10% worse exchange rate; target = +20–35% net. Require an emergency reserve of 6–12 months.
- **local_expat / intragroup_transfer:** local net against the city map; relocation package kept separate.

Reply: verdict (accept, negotiate with a number, decline), current × offer table on the 3 bases, and stated assumptions.
