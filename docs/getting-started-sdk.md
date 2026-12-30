# Getting started with the Python SDK

The web UI is the fastest way to *see* Planck. The SDK is for when the UI
falls short: scheduled runs, integration into your own pipelines, or
embedding the platform in an internal tool.

**Everything you can do in the UI can be automated via the SDK** — same
platform, same executions, same labels.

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

## 3. Quickstart: run your first execution

```python
from planck_sdk import PlanckUser

user = PlanckUser(api_key="your-api-key")

# Is the platform reachable?
print(user.health_check())

# Your digital twins, created in the platform UI
for twin in user.list_digital_twins():
    print(twin["id"], twin["name"])

# Run a parametric circuit built server-side from your data
result = user.run(data=[1, 0], algorithm="bell", shots=1024)
print(result.counts, result.runtime_ms, result.backend)
```

A runnable end-to-end script lives in
[`ask/`](https://github.com/Planck-Technologies/Community_QSaaS-Planck/tree/main/ask),
and more examples (VQE, Grover, custom QASM, transpile + visualize) in
[`sdk/python/examples/`](https://github.com/Planck-Technologies/Community_QSaaS-Planck/tree/main/sdk/python/examples).

## 4. UI ↔ SDK equivalence

| In the UI | In the SDK |
|-----------|------------|
| Run a circuit from your data | `user.run(data=..., algorithm=...)` |
| Simulate a hand-written QASM circuit | `user.simulate(qasm=..., shots=...)` |
| Generate / transpile / visualize a circuit | `user.generate_circuit(...)` / `user.transpile(...)` / `user.visualize(...)` |
| List your digital twins | `user.list_digital_twins()` |
| Inspect a twin's analysis | `user.get_digital_twin(...)` |
| Execution history (dashboard) | `user.list_executions()` |

The SDK enforces the same platform rules as the UI: 1 request every 3
seconds, 1 MB payloads, and it surfaces quota/rate-limit errors as
`APIError` with retry information.

## 5. Where the numbers come from

The SDK returns the same engine outputs as the UI. The current reproducible
benchmark figures live in the public suite:
**[Planck-Lab](https://github.com/Planck-Technologies/Planck-Lab)**.

---

## What's next

- [Finance twins in depth — inputs, outputs, labels](finance-twins.md)
- [Prefer the UI? Getting started with the web platform](getting-started-ui.md)

> **Disclaimer.** Planck's *quantum-inspired* route is **classical
> computation**, always labeled as such — in the UI, the API and the SDK.
> Planck does not claim quantum advantage today; when QPUs mature, twins
> upgrade without a platform change.
