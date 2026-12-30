> **Disclaimer.** For enterprise data-security and cybersecurity reasons, this repository is a **simplified community replica** of the production Planck architecture. It mirrors the real platform at a high level so you can evaluate the product and integrate the SDK; it is not the production codebase.

# Planck — Decision Intelligence as a Service

[![PyPI version](https://img.shields.io/pypi/v/planck_sdk.svg?color=lightgrey)](https://pypi.org/project/planck_sdk/)
[![Python versions](https://img.shields.io/pypi/pyversions/planck_sdk.svg?color=lightgrey)](https://pypi.org/project/planck_sdk/)
[![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)](sdk/python/LICENSE)

Planck is a **vertical-agnostic decision-intelligence SaaS**. You bring
operational data; Planck's digital twins measure how your current process
performs, optimize the decision, and quantify the gap — with measured
results, reproducible benchmarks and no black boxes.

The platform is domain-independent by design. The **first production
vertical is treasury & markets finance** (collateral allocation, RFQ
execution, portfolio risk); new verticals plug into the same twin, baseline
and labeling infrastructure.

- **Live platform:** [www.plancktechnologies.xyz](https://www.plancktechnologies.xyz)
- **Current benchmark numbers:** [Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)
- **Python SDK:** `pip install planck_sdk`

![Planck platform](docs/assets/planck-platform-login.jpg)

---

## The problem

Operations teams allocate resources, route requests and monitor risk with
manual processes or rule-based tools. The value lost to suboptimal decisions
is real — but usually **unmeasured**. Planck makes that value visible first,
then helps you capture it.

## How it works — no code required

The web platform is the primary way to use Planck. A new user can go from
sign-up to a measured report without writing a single line of code:

1. **Connect sandbox data** (or upload your CSV) — realistic synthetic data
   is included, nothing sensitive.
2. **Run your twin and compare vs your current approach** — every run is
   benchmarked against a naive baseline, and every number is labeled
   (Measured / Synthetic / Projection).
3. **Export the report** — a PDF with the KPIs, ready to share with your
   team.

Full guided tour: **[docs/getting-started-ui.md](docs/getting-started-ui.md)**

## When the UI is not enough: the Python SDK

Everything you can do in the UI can be automated with the
[`planck_sdk`](https://pypi.org/project/planck_sdk/) Python package — same
twins, same runs, same results:

```python
from planck_sdk import PlanckUser

user = PlanckUser(api_key="your-api-key")   # Settings -> API Keys in the platform
result = user.run(data=[1, 0], algorithm="bell", shots=1024)
print(result.counts, result.runtime_ms)
```

A runnable end-to-end example lives in **[ask/](ask/README.md)**; the SDK
quickstart and UI↔SDK equivalence are in
**[docs/getting-started-sdk.md](docs/getting-started-sdk.md)**.

## The first vertical: finance twins

| Twin | What it optimizes |
|------|-------------------|
| **Collateral & Liquidity** | Minimum-cost allocation of accounts to payment obligations, under buffers, haircuts and transfer limits |
| **Execution RFQ** | Multi-venue quote routing by *net* price (fees included), benchmarked against best-headline-price routing |
| **Risk Scenario** | Portfolio VaR/CVaR via historical simulation and seeded Monte Carlo, fast enough for intraday decisions |

Inputs, outputs, KPIs and labeling per module:
**[docs/finance-twins.md](docs/finance-twins.md)**

## Architecture at a glance

One deployable unit: the web UI and the Python SDK share the same API, so
they can never drift apart.

```
Browser / Python SDK
       │  HTTP + SSE
       ▼
Next.js app (UI + API)  →  business logic (twins, baselines, labels)
                        →  persistence + optional native fast paths
```

Every run is benchmarked against a naive baseline and every number is
labeled (Measured / Synthetic / Projection). The full tour:
**[docs/architecture.md](docs/architecture.md)**

## Measured, not promised

We don't publish marketing multipliers. The current, reproducible numbers
for each twin live in our public benchmark suite:
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)** — run
them yourself.

## Honest quantum labeling

> **Disclaimer.** Planck's *quantum-inspired* route is **classical
> computation** (simulated annealing and related heuristics) and is always
> labeled as such in the UI, the API and the SDK. Planck does **not** claim
> quantum advantage today. When QPUs mature, twins upgrade without a
> platform change.

## Documentation

- [Getting started with the web UI](docs/getting-started-ui.md)
- [Getting started with the Python SDK](docs/getting-started-sdk.md)
- [SDK example — ask/](ask/README.md)
- [Tutorials](docs/tutorials.md)
- [Finance twins in depth](docs/finance-twins.md)
- [Architecture tour](docs/architecture.md)
- [Developer documentation (this repository)](docs/development.md)

## License

The Python SDK is distributed under the MIT License (see
[sdk/python/LICENSE](sdk/python/LICENSE)).
