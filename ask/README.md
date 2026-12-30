# ask/ — Planck SDK example

A minimal, runnable example of how to use the official
[`planck_sdk`](https://pypi.org/project/planck_sdk/) Python package against
the live Planck platform.

## 1. Install

```bash
pip install planck_sdk
```

## 2. Get an API key

1. Sign in at [www.plancktechnologies.xyz](https://www.plancktechnologies.xyz)
2. Go to **Settings → API Keys**
3. Generate a key and store it somewhere safe — it is shown only once.

Export it as an environment variable (recommended):

```bash
export PLANCK_API_KEY="your-api-key"
```

## 3. Run the example

```bash
python ask/quickstart.py
```

The script:

1. Checks platform connectivity (`health_check`).
2. Lists your digital twins (`list_digital_twins`).
3. Runs a small parametric circuit (`run`).
4. Runs a what-if style comparison across shot counts and prints the
   difference — the same "compare vs a baseline" idea the UI uses.

Automated runs land in the same execution history as manual ones, so
anything you script shows up on your dashboard like any other run.

## What to read next

- [Getting started with the Python SDK](../docs/getting-started-sdk.md)
- [More examples](../sdk/python/examples/basic_usage.py)
- [Colab quickstart notebook](../sdk/python/examples/planck_colab_quickstart.ipynb)
