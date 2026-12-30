"""
Planck SDK — minimal quickstart
===============================

Works in standard Python, Jupyter / Google Colab, or any IDE.

Installation (run once):
    pip install planck_sdk

Get your API key at:
    https://www.plancktechnologies.xyz  (Settings -> API Keys)

Set it as an environment variable before running:
    export PLANCK_API_KEY="your-api-key"
"""

import os

from planck_sdk import PlanckUser
from planck_sdk import AuthenticationError, APIError, CircuitError, ValidationError

API_KEY = os.environ.get("PLANCK_API_KEY", "YOUR_API_KEY_HERE")

user = PlanckUser(api_key=API_KEY)


def main() -> None:
    # 1. Connectivity: is the platform reachable?
    health = user.health_check()
    print(f"[health] status={health.get('status')}")

    # 2. List your digital twins (created in the platform UI).
    twins = user.list_digital_twins()
    print(f"[twins]  {len(twins)} twin(s) in this account")

    # 3. Run a small parametric circuit.
    #    The circuit is built server-side from your data; executions run on
    #    labeled simulated backends, never on physical QPUs.
    result = user.run(data=[1, 0], algorithm="bell", shots=1024)
    print(f"[run]    counts={result.counts}  runtime={result.runtime_ms:.1f}ms")
    print(f"[run]    backend={result.backend}  shots={result.shots}")

    # 4. Simple what-if: same data, two shot budgets, compare the outcomes.
    #    This mirrors how the platform benchmarks a decision against a
    #    baseline: identical inputs, one changed parameter.
    baseline = user.run(data=[1, 0], algorithm="bell", shots=256)
    scaled = user.run(data=[1, 0], algorithm="bell", shots=4096)
    print(f"[whatif] shots=256  -> {baseline.counts}")
    print(f"[whatif] shots=4096 -> {scaled.counts}")


if __name__ == "__main__":
    try:
        main()
    except AuthenticationError:
        print("Auth error — set PLANCK_API_KEY or replace YOUR_API_KEY_HERE above.")
    except (CircuitError, APIError, ValidationError) as exc:
        print(f"Error: {exc}")
