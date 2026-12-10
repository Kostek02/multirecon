# Episode explanation: ep_20261209T150233_q_learning_s90

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 20 steps (critical=0.00, service=0.62, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=51.9443 runner_up=58.6604
- Step 2: service_scan(corp) — Q margin=61.0929 runner_up=26.9974
- Step 3: service_scan(corp) — Q margin=24.7067 runner_up=2.6825
- Step 4: subnet_discovery(corp) — Q margin=20.3534 runner_up=2.5948
- Step 5: subnet_discovery(ops) — Q margin=34.3134 runner_up=3.9
- Step 6: service_scan(ops) — Q margin=16.3835 runner_up=0.0
- Step 7: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 20: host_discovery(corp) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **14** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3**
