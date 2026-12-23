# Getting started with the Planck web UI

This guide walks you through the platform from zero to your first measured
report — **no code required**. Budget about 10 minutes.

---

## 1. Create your account

1. Go to [www.plancktechnologies.xyz](https://www.plancktechnologies.xyz) and
   open the **Platform**.
2. Sign up with your email, or continue as a guest to look around first
   (guest sessions are limited; create an account to keep your twins).

Each time you cross from the landing into the platform, a short animated
introduction plays while your data loads (it may finish early — that's by
design). You can skip it with **Esc** and replay it later from
**Settings → Preferences → Welcome tutorial**.

## 2. Create your first twin

A *twin* is a saved, reusable instance of one of the three finance modules:

- **Collateral & Liquidity** — min-cost allocation of accounts to obligations.
- **Execution RFQ** — multi-venue quote routing by net price.
- **Risk Scenario** — portfolio VaR/CVaR scenarios.

From the finance section of the platform, pick the module that matches your
workflow and give the twin a name. Twins are **private by default**; you can
publish a twin's *definition* (never your data or results) to the community
later if you want.

## 3. Use the included sandbox data

You don't need real data to evaluate Planck. Every module ships with a
**built-in synthetic demo snapshot**:

- Realistic structure (accounts, obligations, quotes, positions…)
- Fully reproducible (seeded)
- Nothing sensitive — it never touches your systems

Runs against the demo snapshot are always labeled **Synthetic** in the UI, so
you can never mistake them for measured results on your own data.

When you're ready, upload a CSV with your own snapshot instead. The upload
never leaves your account, and per-user storage is capped.

## 4. Run and compare vs your current approach

Every twin run produces two things side by side:

- **The optimized result** — allocations / routing / risk metrics from the
  twin's engine.
- **A naive baseline** — what a simple rule-based approach would have done
  (e.g. best-headline-price routing for RFQ).

The KPI panel quantifies the difference — this is the "money on the table"
made visible. For the current reproducible benchmark numbers across modules,
see the public suite at
[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab).

Every number carries a label:

| Label | Meaning |
|-------|---------|
| **Measured** | Computed from the data you provided |
| **Synthetic** | Computed from the built-in demo/sandbox data |
| **Projection** | Experimental *quantum-inspired* route — classical heuristics, clearly labeled, never a QPU result |

## 5. Export the report

When a comparison looks good, export it: the platform generates a **PDF
report with the KPIs** of the run — optimized vs baseline, labels included —
ready to share with your team or attach to an internal review.

The typical path from here: validate on your own data, then scale to
production — either keep working in the UI, or automate the same workflow
with the [Python SDK](getting-started-sdk.md).

---

## What's next

- 🐍 [Getting started with the Python SDK](getting-started-sdk.md)
- 💹 [Finance twins in depth](finance-twins.md)

> **Disclaimer.** Planck's *quantum-inspired* route is **classical
> computation**, always labeled as such. Planck does not claim quantum
> advantage today; when QPUs mature, twins upgrade without a platform change.
