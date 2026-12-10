# Episode explanation: ep_20261209T150230_q_learning_s78

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 16 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 9.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [7, 8, 10, 12, 13, 14, 15, 16]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=51.9443 runner_up=58.6604
- Step 2: service_scan(corp) — Q margin=62.1553 runner_up=14.3439
- Step 3: subnet_discovery(ops) — Q margin=21.9516 runner_up=7.41
- Step 4: host_discovery(dmz) — Q margin=4.6573 runner_up=0.0
- Step 5: service_scan(ops) — Q margin=2.0135 runner_up=0.0
- Step 6: pivot(bastion01) — Q margin=6.27 runner_up=0.0
- Step 7: host_discovery(ops) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0705 runner_up=0.0
- Step 9: host_discovery(secure) — Q margin=7.41 runner_up=0.0
- Step 10: host_discovery(ops) — Q margin=0.0 runner_up=0.0
- Step 11: service_scan(dmz) — Q margin=0.38 runner_up=0.0
- Step 12: service_scan(dmz) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(ops) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(secure) — Q margin=0.0 runner_up=0.0
- Step 15: service_scan(corp) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(secure) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **10** steps
- Exploitation success: **False**
- Oracle alignment score: **0.375**
