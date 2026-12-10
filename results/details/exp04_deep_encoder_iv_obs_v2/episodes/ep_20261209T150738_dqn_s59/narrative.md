# Episode narrative: ep_20261209T150738_dqn_s59

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=4.8529 | — |
| 3 | host_discovery(corp) | 0 | 0.00 | Q margin=0.1234 | redundant |
| 4 | host_discovery(corp) | 5 | 0.00 | Q margin=0.1234 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=3.1223 | — |
| 6 | service_scan(dmz) | 0 | 0.00 | Q margin=3.1733 | redundant |
| 7 | service_scan(dmz) | 4 | 0.00 | Q margin=3.1733 | — |
| 8 | pivot(apex01) | 1 | 0.00 | Q margin=11.9405 | — |
| 9 | service_scan(sink) | 12 | 0.00 | Q margin=3.9953 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=0.7146 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=11.7984 | — |
| 12 | host_discovery(dc) | 1 | 1.00 | Q margin=3.7432 | — |

## ASCII summary

```
Episode: ep_20261209T150738_dqn_s59  strategy=dqn  seed=59  backend=stochastic_fixture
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
   3  host_discovery(corp)           —   0.15   0.15   0.00     -3.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  host_discovery(corp)         +5h   0.40   0.15   0.00     49.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.40   0.15   0.00     33.0      17
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(dmz)              —   0.40   0.15   0.00     -5.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(dmz)         +2h,+2s   0.50   0.25   0.00     27.0      11
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  pivot(apex01)              +1net   0.50   0.25   0.00     33.0       9
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(sink)        +6h,+6s   0.80   0.55   0.00     87.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.95   0.70   0.00     42.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.95   0.70   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  host_discovery(dc)           +1h   1.00   0.70   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.70, reason=budget_exhausted
Critical discovered at step 12
```
