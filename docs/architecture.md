# Planck architecture — a simplified tour

This is a high-level, public-friendly map of how the Planck platform is put
together. It mirrors the internal architecture at a simplified level — enough
to understand where your data goes, how runs are produced, and why every
number carries a label.

---

## The 30-second diagram

```
 Browser / Python SDK
        │  HTTP + SSE
        ▼
 ┌─────────────────────────────┐
 │  Next.js app (UI + API)     │   Presentation + API layer
 │  app/  components/          │
 ├─────────────────────────────┤
 │  Business logic (pure TS)   │   lib/
 │  solvers · twins · labels   │
 ├─────────────────────────────┤
 │  SQLite (per-platform DB)   │   users · twins · runs
 ├─────────────────────────────┤
 │  Optional native C++        │   scripts/ (fast paths, TS fallback)
 └─────────────────────────────┘
```

One deployable unit, four logical layers. The same code serves the web UI
and the API that the Python SDK talks to — so the UI and the SDK can never
drift apart.

## Layer by layer

### 1. Presentation — the web UI

The landing and the platform are a single Next.js application:

- **Landing** — public pages, the pain-point hero, and the short onboarding
  transition that plays when you cross between the landing and the platform.
- **Platform (`/qsaas`)** — dashboard, runner, templates, billing and
  settings behind sign-in (or a capped guest session).

The UI never talks to the database directly; everything goes through the API
layer.

### 2. API layer

HTTP route handlers plus a Server-Sent Events stream for live run updates.
Each request passes through a small pipeline:

```
validate payload → authenticate (session or API key) → quota checks
→ rate limit → run → store → labeled response
```

The SSE stream is how the dashboard updates in real time: new runs are
pushed to open tabs instead of being polled.

### 3. Business logic

Plain TypeScript, no framework magic:

- **Twin modules** — the three finance verticals
  (`collateral-liquidity`, `execution-rfq`, `risk-scenario`), each exposing
  the same contract: inputs → run → KPIs → report.
- **Baselines** — every run is benchmarked against a naive baseline, so
  improvement is measured, not asserted.
- **Labeling** — every number produced anywhere in the system is tagged as
  **Measured**, **Synthetic** or **Projection**, and that label travels with
  the number through the API, the SDK and the UI.
- **Hybrid engines** — exact classical solvers where they exist, plus
  *quantum-inspired* heuristics (simulated annealing and friends) for hard
  instances. Quantum-inspired means classical hardware; Planck does not
  claim quantum advantage today.

### 4. Persistence and native accelerators

- **SQLite** holds users, twin definitions and run history. It lives on a
  persistent volume in production, and a client-side cache smooths over any
  gap.
- **Optional C++ binaries** accelerate hot paths for very large inputs.
  They are compiled at build time; if they are missing, the platform falls
  back silently to the TypeScript implementation with identical results.

## How a run flows end to end

```
You click "Run" (or call the SDK)
   → API validates and authenticates
   → the twin module runs (classical and/or quantum-inspired engine)
   → KPIs are computed against the naive baseline
   → the run is stored with its labels
   → the UI updates live over SSE, the SDK gets the same JSON
```

## The Python SDK

[`planck_sdk`](https://pypi.org/project/planck_sdk/) is a thin, typed client
over the same API the UI uses. Backends, algorithms and labels are defined
identically on both sides — UI and SDK results are interchangeable, which is
what makes "start in the UI, automate later" real.

## Deployment

A single Docker container running the standalone Next.js server, deployed on
Railway with a persistent volume for the database. Liveness is a simple
`GET /api/health`. There is no separate worker fleet to operate: the
platform is deliberately boring infrastructure around the interesting part —
the twins.

## Where the numbers live

We keep **no hardcoded benchmark figures** in the product or in these docs.
The current measured numbers, with reproducible methodology, live in
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)**.
