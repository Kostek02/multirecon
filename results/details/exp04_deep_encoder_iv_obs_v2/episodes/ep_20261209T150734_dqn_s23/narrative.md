# Episode narrative: ep_20261209T150734_dqn_s23

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=4.8529 | — |
| 3 | host_discovery(corp) | 5 | 0.00 | Q margin=0.1234 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=3.4338 | — |
| 5 | service_scan(dmz) | 4 | 0.00 | Q margin=3.1733 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.3394 | — |
| 7 | service_scan(sink) | 10 | 0.00 | Q margin=3.8888 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=1.0765 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=5.0649 | — |
| 10 | service_scan(corp) | 5 | 0.00 | Q margin=2.7482 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=0.0466 | — |
| 12 | host_discovery(dc) | 0 | 1.00 | Q margin=5.3206 | redundant |

## ASCII summary

```
Episode: ep_20261209T150734_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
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
   3  host_discovery(corp)         +5h   0.40   0.15   0.00     49.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.40   0.15   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +2h,+2s   0.50   0.25   0.00     27.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.50   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +5h,+5s   0.75   0.50   0.00     72.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  service_scan(ops)         +3h,+3s   0.90   0.65   0.00     42.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.90   0.65   0.00     33.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(corp)           +5s   0.90   0.90   0.00     22.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  11  host_discovery(dc)           +1h   0.95   0.90   1.00      9.0       1 *crit*
      valid_actions=11
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
  12  host_discovery(dc)             —   0.95   0.90   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 11
```
