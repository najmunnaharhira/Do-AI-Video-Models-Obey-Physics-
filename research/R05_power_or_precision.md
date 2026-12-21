# How precisely could the study estimate a prompt effect?

Planning note for the [analysis plan](26_analysis_plan.md). These calculations use the proposed allocation only. The pilot has one planned request per provider, task and arm. It tests feasibility and cannot estimate repeatability within those cells.

The target for one model is the difference in usable-output proportions (detailed minus plain), averaged equally over domains and then equally over tasks within each domain. The three domains contain five mechanics, three fluid and three optics tasks. Assume all requests are issued, with known binary outcomes. Set both arm probabilities to 0.5 for maximum marginal variance. Assume independent tasks and arms. Within each model, task and arm, allow repeated outputs to have a common correlation ρ.

| Requests per task and arm per model | Total across four models | ρ = 0 | ρ = 0.1 | ρ = 0.3 |
|---:|---:|---:|---:|---:|
| 3 | 264 | ±24.8 | ±27.2 | ±31.4 |
| 6 | 528 | ±17.6 | ±21.5 | ±27.8 |
| 12 | 1,056 | ±12.4 | ±18.0 | ±25.7 |

Entries are approximate marginal 95% half-widths in percentage points for one model. Each task in a domain of size k has weight 1/(3k). Summing the squared weights gives S = (1/5 + 1/3 + 1/3)/9. With n repeats the variance of the contrast under these assumptions is 0.5 × S × [1 + (n − 1)ρ] / n. Multiply its square root by 196 for the displayed units. The normal approximation is illustrative, especially with small counts. Correlation across arms, service changes, unknown outcomes and simultaneous inference can change precision.

At the proposed 264 requests, a 10-point difference would be smaller than even the independent scenario's half-width. Keep comparisons descriptive. Choose a meaningful effect and budget before any design change. The larger totals are sensitivity scenarios only.

Reproduce from the repository root with `python -B research/tools/precision.py`. The script also checks pilot IDs, arm balance and exact prompt text against the proposed bank.
