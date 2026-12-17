# Getting started with the Python SDK

The web UI is the fastest way to *see* Planck. The SDK is for when the UI
falls short: scheduled runs, integration into your own pipelines, batch
comparisons, or embedding twins in an internal tool.

**Everything you can do in the UI can be automated via the SDK** — same
twins, same engines, same labels.

The package is [`planck_sdk`](https://pypi.org/project/planck_sdk/):
zero dependencies, Python ≥ 3.8, standard library only.

---

## 1. Install

```bash
pip install planck_sdk
```

In a notebook (Jupyter / Colab):

```python
!pip install -q planck_sdk
```

## 2. Get your API key

1. Sign in at [www.plancktechnologies.xyz](https://www.plancktechnologies.xyz)
2. Go to **Settings → API Keys**
3. Generate a key and store it somewhere safe — it is shown only once.

Keep the key out of source control. Environment variables work well:

```python
import os
from planck_sdk import PlanckUser

user = PlanckUser(api_key=os.environ["PLANCK_API_KEY"])
```

## 3. Quickstart: create a twin, run it, read the results

```python
from planck_sdk import PlanckUser

user = PlanckUser(api_key="your-api-key")

# The three finance modules:
#   "collateral-liquidity" | "execution-rfq" | "risk-scenario"
print(user.list_finance_modules())

# Create a saved, reusable twin (private by default)
twin = user.create_twin(
    module_id="collateral-liquidity",
    name="My first collateral twin",
    description="Evaluating Planck vs our manual allocation",
)

# Run it against the built-in synthetic demo snapshot (labeled Synthetic)
run = user.run_twin(twin_id=twin["id"], use_demo=True)

print(run["status"])        # e.g. "completed"
print(run["isSynthetic"])   # True for demo data — always labeled
print(run["kpis"])          # optimized-vs-baseline KPIs
```

Prefer not to save a twin first? Run a module ad-hoc:

```python
run = user.run_twin(module_id="execution-rfq", use_demo=True)
```

With your own data, pass a `snapshot` instead of `use_demo` — results are
then labeled **Measured**:

```python
run = user.run_twin(twin_id=twin["id"], snapshot=my_snapshot)
```

The experimental *quantum-inspired* route is opt-in and honestly labeled
(classical simulated annealing — **never** a QPU execution):

```python
run = user.run_twin(twin_id=twin["id"], use_demo=True,
                    compute_mode="quantum-inspired", seed=42)
```

See [`sdk/python/examples/`](https://github.com/Planck-Technologies/Community_QSaaS-Planck/tree/main/sdk/python/examples)
for a runnable script and a Colab notebook.

## 4. UI ↔ SDK equivalence

| In the UI | In the SDK |
|-----------|------------|
| Create a twin from a module | `user.create_twin(module_id=..., name=...)` |
| List your twins | `user.list_twins()` (community twins: `scope="public"`) |
| Publish a twin definition | `user.publish_twin(twin_id)` |
| Run with sandbox data | `user.run_twin(..., use_demo=True)` |
| Run with your CSV/snapshot | `user.run_twin(..., snapshot=...)` |
| Compare vs naive baseline | `run["kpis"]` in every run response |
| Duplicate / delete twins | `user.duplicate_twin(...)` / `user.delete_twin(...)` |
| Raw circuit simulation (advanced) | `user.simulate(...)`, `user.run(...)` |

The SDK enforces the same platform rules as the UI: 1 request every 3
seconds, 1 MB payloads, and it surfaces quota/rate-limit errors as
`APIError` with retry information.

## 5. Where the numbers come from

The SDK returns the same engines' outputs as the UI. The current reproducible
benchmark figures for each module live in the public suite:
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)**.

---

## What's next

- 💹 [Finance twins in depth — inputs, outputs, labels](finance-twins.md)
- 🖥️ [Prefer the UI? Getting started with the web platform](getting-started-ui.md)

> **Disclaimer.** Planck's *quantum-inspired* route is **classical
> computation**, always labeled as such — in the UI, the API and the SDK
> (`isSynthetic`, `executionMode`, `solverActual`). Planck does not claim
> quantum advantage today; when QPUs mature, twins upgrade without a platform
> change.
