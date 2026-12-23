# Tutorials

Short, task-oriented recipes. Each one stands alone — pick whatever matches
what you want to do. New here? Start with
[getting started with the web UI](getting-started-ui.md).

---

## 1. Your first measured report in 5 minutes

**Goal:** run a twin on sandbox data and export a report you can share.

1. Sign in at [www.plancktechnologies.xyz](https://www.plancktechnologies.xyz)
   (guest works for a look around; an account keeps your twins).
2. Open the finance section and create a twin on the **Collateral &
   Liquidity** module — sandbox data is already wired in.
3. Click **Run**. Watch the run land live on the dashboard.
4. Open the run: every KPI is benchmarked against the naive baseline and
   carries its label.
5. Export the report as PDF — that's the artefact you hand to your team.

## 2. Bring your own data (CSV)

**Goal:** benchmark the platform against *your* current approach.

1. From your twin, choose **Upload CSV** instead of sandbox data.
2. Match your columns to the module's expected inputs — the uploader tells
   you what is missing.
3. Run and compare against the same naive baseline.

Tips:

- Start with a small slice (a few hundred rows) to validate the mapping,
  then scale up. Very large inputs are handled by the native fast path
  automatically — see [architecture](architecture.md).
- Your data and results are private by default. Only a twin's *definition*
  can ever be published, never its data.

## 3. Automate a daily run with the Python SDK

**Goal:** the same twin, every morning, no clicks.

Create an API key in **Settings → API Keys**, then:

```python
# daily_run.py
from planck_sdk import PlanckUser

user = PlanckUser(api_key="YOUR_API_KEY")
run = user.run_twin(module_id="collateral-liquidity", use_demo=True)

for kpi, value in run["kpis"].items():
    print(f"{kpi}: {value}  [{run['labels'][kpi]}]")
```

Schedule it however you like — for example with cron:

```cron
0 7 * * *  /usr/bin/python3 /opt/planck/daily_run.py >> /var/log/planck.log 2>&1
```

or as a GitHub Actions cron job with the API key stored as a secret. UI runs
and SDK runs are the same objects — anything you automate shows up on your
dashboard like any other run.

## 4. Read the labels: Measured / Synthetic / Projection

Every number Planck shows carries one of three labels:

| Label | Meaning |
|-------|---------|
| **Measured** | Computed from real inputs in this run — you can reproduce it |
| **Synthetic** | Produced by the labeled synthetic engine (e.g. simulated backends); clearly marked, never dressed up as hardware |
| **Projection** | An estimate about the future (e.g. QPU-era expectations) |

Rule of thumb: decisions on **Measured**, exploration with **Synthetic**,
planning with **Projection**. If a number has no label, it's a bug —
tell us.

## 5. Share a twin with the community

**Goal:** let others reuse what you built — without exposing your data.

1. Open your twin and choose **Publish definition**.
2. Only the twin's *definition* (module, parameters, structure) is shared.
   Your CSVs, runs and results stay private.
3. Browse community twins from the templates section to start from someone
   else's definition instead of a blank slate.

---

Something missing or unclear? Open an issue in this repository — these
tutorials are meant to grow with real questions.
