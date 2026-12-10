# Episode narrative: ep_20261209T150536_dqn_s62

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 62
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=10.9653 | — |
| 3 | service_scan(corp) | 6 | 0.00 | Q margin=0.8503 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=6.9136 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=2.4519 | — |
| 6 | service_scan(ops) | 0 | 0.00 | Q margin=3.6674 | redundant |
| 7 | service_scan(ops) | 0 | 0.00 | Q margin=3.6674 | redundant |
| 8 | service_scan(ops) | 0 | 0.00 | Q margin=3.6674 | redundant |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=3.6674 | redundant |
| 10 | host_discovery(ops) | 0 | 0.00 | Q margin=3.5011 | redundant |

## ASCII summary

```
Episode: ep_20261209T150536_dqn_s62  strategy=dqn  seed=62  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(corp)        +3h,+3s   0.30   0.30   0.00     42.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.30   0.30   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(ops)         +3h,+3s   0.45   0.45   0.00     42.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  service_scan(ops)              —   0.45   0.45   0.00     -5.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(ops)              —   0.45   0.45   0.00     -5.0       7
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(ops)              —   0.45   0.45   0.00     -5.0       4
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(ops)              —   0.45   0.45   0.00     -5.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(ops)            —   0.45   0.45   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.45, reason=budget_exhausted
```
