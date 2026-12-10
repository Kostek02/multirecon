# Episode narrative: ep_20261209T150736_dqn_s44

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5178 | — |
| 3 | host_discovery(corp) | 0 | 0.00 | Q margin=0.1234 | redundant |
| 4 | host_discovery(corp) | 4 | 0.00 | Q margin=0.1234 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=4.2483 | — |
| 6 | service_scan(dmz) | 2 | 0.00 | Q margin=3.1733 | — |
| 7 | pivot(apex01) | 1 | 0.00 | Q margin=12.4609 | — |
| 8 | service_scan(sink) | 10 | 0.00 | Q margin=3.0529 | — |
| 9 | service_scan(corp) | 6 | 0.00 | Q margin=3.6339 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=3.961 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=20.3651 | — |
| 12 | host_discovery(dc) | 1 | 1.00 | Q margin=6.9225 | — |

## ASCII summary

```
Episode: ep_20261209T150736_dqn_s44  strategy=dqn  seed=44  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(corp)           —   0.20   0.20   0.00     -3.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  host_discovery(corp)         +4h   0.40   0.20   0.00     39.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.40   0.20   0.00     33.0      17
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(dmz)         +1h,+1s   0.45   0.25   0.00     12.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  pivot(apex01)              +1net   0.45   0.25   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(sink)        +5h,+5s   0.70   0.50   0.00     72.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   9  service_scan(corp)        +1h,+5s   0.75   0.75   0.00     32.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  service_scan(ops)         +3h,+3s   0.90   0.90   0.00     42.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.90   0.90   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  host_discovery(dc)           +1h   0.95   0.90   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.90, reason=budget_exhausted
Critical discovered at step 12
```
