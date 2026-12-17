# Finance twins in depth

Planck ships three finance digital-twin modules. Each one answers a concrete
treasury/markets question, benchmarks itself against a naive baseline on
every run, and labels every number it produces.

**Current measured numbers** for all three modules live in the public,
reproducible benchmark suite:
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)**.
We deliberately keep no hardcoded figures in these docs — benchmarks evolve.

Module IDs (used by the API and the SDK):

| Module | `module_id` |
|--------|-------------|
| Collateral & Liquidity | `collateral-liquidity` |
| Execution RFQ | `execution-rfq` |
| Risk Scenario | `risk-scenario` |

---

## Collateral & Liquidity

**Question it answers:** *which accounts should fund which payment
obligations, at the lowest cost, without breaching buffers or limits?*

**What it optimizes.** A minimum-cost-flow allocation from funding accounts
to obligations. The baseline is an exact solver, so the reported optimality
gap is meaningful — not heuristic hand-waving.

**Inputs (snapshot).**

- `accounts`: id, currency, balance, buffer reserve, haircut, transfer
  limit, funding cost (bps)
- `obligations`: id, currency, amount due, cutoff time, eligible accounts
- `scenario` knobs: stress multiplier (scales obligations), solver options

**Outputs.**

- Per-account allocations and per-obligation funding
- KPIs: total funded, **shortfall** (reported honestly when capacity can't
  cover demand under stress — capacities are never silently violated),
  total cost, **optimality gap %**, hard violations

**How to read it.** If the twin's total cost is lower than your current
rule-based allocation (e.g. "fund from the biggest account first"), the
difference is measurable savings. Under stress scenarios, watch the
shortfall: it tells you *when* your liquidity structure breaks, not just
*that* it breaks.

## Execution RFQ

**Question it answers:** *across the venues that quoted my RFQ, where should
I actually route — once fees are included?*

**What it optimizes.** Net-price allocation across venue quotes. Every run
is benchmarked against the **naive best-headline-price** routing — the
common trap where the cheapest-looking quote loses once venue fees are
accounted for.

**Inputs (snapshot).**

- RFQ order: instrument, side, size
- Venue quotes: headline price, fee schedule, TTL (expired quotes are
  excluded at the decision time)
- `scenario` knobs: decision time (replay), lot size

**Outputs.**

- Per-venue routing and fills, fill rate
- KPIs: **net cost vs naive-benchmark net cost**, shortfall vs benchmark
  (bps), optimality gap %
- Fill-rate predictions are **not fabricated**: when the data doesn't
  support one, the run says so explicitly

**How to read it.** `netCost < benchmarkNetCost` is money captured versus
the naive routing decision. Run it on historical RFQ replays to quantify
what headline-price routing has been costing the desk.

## Risk Scenario

**Question it answers:** *what can this portfolio lose, and will I know
early enough to act intraday?*

**What it computes.** Portfolio **VaR/CVaR** via historical simulation and
seeded Monte Carlo, with a parametric-normal reference for comparison.
Designed for decision support — it is not a regulatory VaR certification.

**Inputs (snapshot).**

- Portfolio positions and values
- Return observations (minimum sample sizes are enforced — a VaR computed
  on too little data is rejected rather than reported)
- `scenario` knobs: confidence level, horizon, seed (reproducible)

**Outputs.**

- VaR and CVaR at the chosen confidence level, per method
- KPIs: risk estimates with their method lineage (each computation step is
  recorded), so you can audit exactly how a number was produced

**How to read it.** Compare historical-simulation VaR against the Monte
Carlo and parametric references: agreement across methods is a sanity
signal; divergence is where you dig. Latency is part of the value — the
suite at [Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)
tracks whether the metrics stay fast enough for intraday decisions.

---

## Labels: Measured / Synthetic / Projection

Every run in the UI, the API and the SDK carries explicit labels:

| Label | When you see it |
|-------|-----------------|
| **Measured** | The run used *your* snapshot data |
| **Synthetic** | The run used the built-in demo/sandbox snapshot (`isSynthetic: true` in API/SDK responses) |
| **Projection** | The experimental *quantum-inspired* route (`executionMode: "quantum-inspired"`, with the actual classical solver disclosed in `solverActual`) |

## The quantum-inspired route, honestly

The optional `quantum-inspired` compute mode is **classical computation**
(simulated annealing and related heuristics). It is always labeled, its
warnings state plainly that no QPU or QAOA hardware was involved, and the
exact classical baseline is always shown next to it.

> **Disclaimer.** Planck does **not** claim quantum advantage today.
> Quantum-inspired means classical, labeled. When QPUs mature, your twins
> upgrade without a platform change — same definitions, same snapshots,
> same KPIs.

---

## See also

- 🚀 [Getting started with the web UI](getting-started-ui.md)
- 🐍 [Getting started with the Python SDK](getting-started-sdk.md)
- 📊 [Planck-Lab — public benchmark suite](https://github.com/Planck-Technologies/Planck-Lab)
