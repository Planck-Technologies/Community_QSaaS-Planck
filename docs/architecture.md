# Planck architecture — a simplified tour

> This document is a high-level, public-friendly summary. For enterprise
> data-security and cybersecurity reasons it intentionally omits internal
> detail; it is enough to understand where your data goes and why every
> number carries a label.

---

## The 30-second diagram

```
 Browser / Python SDK
        │  HTTP + SSE
        ▼
 ┌─────────────────────────────┐
 │  Web app (UI + API)         │   Presentation + API layer
 ├─────────────────────────────┤
 │  Business logic             │   twins · baselines · labels
 ├─────────────────────────────┤
 │  Persistence                │   users · twins · runs
 └─────────────────────────────┘
```

One deployable unit, three logical layers. The same API serves the web UI
and the Python SDK — so the two can never drift apart.

## Layer by layer, briefly

1. **Presentation + API.** The web platform (dashboard, runner, templates,
   settings) sits behind sign-in. Every request goes through the same
   pipeline: validate → authenticate → quota and rate limits → run →
   labeled response. Live updates reach the dashboard over Server-Sent
   Events instead of polling.
2. **Business logic.** Twin modules share one contract: inputs → run →
   KPIs → report. Every run is benchmarked against a naive baseline, so
   improvement is measured, not asserted. Every number is tagged
   **Measured**, **Synthetic** or **Projection**, and that label travels
   with it through the API, the SDK and the UI. The optional
   *quantum-inspired* route is classical computation, always labeled as
   such — Planck does not claim quantum advantage today.
3. **Persistence.** Users, twin definitions and run history are stored in
   the platform database. Your data and results are private to your
   account; only a twin's *definition* can ever be published.

## How a run flows end to end

```
You click "Run" (or call the SDK)
   → the API validates and authenticates
   → the twin module runs
   → KPIs are computed against the naive baseline
   → the run is stored with its labels
   → the UI updates live, the SDK gets the same JSON
```

## The Python SDK

[`planck_sdk`](https://pypi.org/project/planck_sdk/) is a thin, typed client
over the same API the UI uses. UI and SDK results are interchangeable —
which is what makes "start in the UI, automate later" real. A runnable
example lives in [`ask/`](../ask/README.md).

## Where the numbers live

We keep **no hardcoded benchmark figures** in the product or in these docs.
The current measured numbers, with reproducible methodology, live in
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)**.
