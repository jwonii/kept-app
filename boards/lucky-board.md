# Lucky Board odds

The regular profile earns a stamp in about two thirds of modeled months, a frame in about one third, and a blackout prize in about 1 in 225. The baseline keen profile earns a blackout in about 1 in 15 months. In the easier scenario, the keen rate rises to about 1 in 5.

## Baseline results

**Assumption.** Everyone gets the same nine cells in the same positions each month. Each cell has a guessed monthly keep probability for each profile, listed in [simulate.py](simulate.py). Cell outcomes are independent within a profile. The rates are per keeper-month within each profile. Any of the three rows, three columns, or two diagonals counts toward the cumulative line thresholds. Blackout requires all nine cells.

| Keeper | 1+ lines | 2+ lines | Blackout |
| --- | ---: | ---: | ---: |
| Casual | 25.269% | 6.018% | 0.0045% |
| Regular | 67.465% | 36.916% | 0.443% |
| Keen | 94.072% | 79.921% | 6.698% |

Run `python3 boards/simulate.py` from the project root to reproduce the table. It uses 200,000 simulated keeper-months per profile and a fixed seed of 20261219. The casual run produced nine blackouts. Exact enumeration gives 0.005604% for that profile under the same assumptions.

## Sensitivity to the cell guesses

**Assumption.** The harder scenario subtracts 10 percentage points from every cell's keep probability. The easier scenario adds 10 points. The table shows harder → baseline → easier with rates calculated by weighting all 512 possible boards by their probabilities.

| Keeper | 1+ lines | 2+ lines | Blackout |
| --- | --- | --- | --- |
| Casual | 10.44% → 25.18% → 44.73% | 1.30% → 6.00% → 16.82% | 0.000212% → 0.005604% → 0.059863% |
| Regular | 47.00% → 67.42% → 84.25% | 18.31% → 36.96% → 60.05% | 0.0705% → 0.4437% → 2.0314% |
| Keen | 82.63% → 93.97% → 99.05% | 57.56% → 79.75% → 94.98% | 1.8039% → 6.7110% → 21.0811% |

The easier board increases the regular frame rate by 23.09 percentage points and multiplies the regular blackout rate by about 4.6. A near-impossible cell makes blackout near-impossible for that group because all nine probabilities multiply. Its placement matters for lines too. The center belongs to four lines, each corner to three, and each edge midpoint to two.

These are scenario estimates. Shared weather, season, or routines can tie cell outcomes together. A single outing might fill several cells, while a seasonal mismatch might make a cell effectively unavailable for a region. Actual prize volumes also depend on how many keepers fall into each profile.

## Prize table

**Proposal.** Award each tier once per keeper per month and let prizes stack. Entry is free.

| Threshold | Prize | Rationale |
| --- | --- | --- |
| 1 line | Dated Lucky Board stamp on the archived board | Gives casual keepers a milestone they can reach in some months. |
| 2 lines | Exclusive frame in the month's design for a displayed keep | The regular baseline gives the frame a recurring role, and the monthly design gives keen keepers a reason to earn it again. |
| Blackout | Exclusive monthly room object for the trophy ledge | Gives a full clear a visible reward that can scale if an easy board clears at the higher modeled rate. |
