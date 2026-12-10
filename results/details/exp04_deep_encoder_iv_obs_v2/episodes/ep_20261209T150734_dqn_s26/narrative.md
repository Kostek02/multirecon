# Episode narrative: ep_20261209T150734_dqn_s26

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 26
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0655 | — |
| 4 | subnet_discovery(corp) | 3 | 0.00 | Q margin=0.568 | — |
| 5 | host_discovery(corp) | 1 | 0.00 | Q margin=0.3788 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.2092 | — |
| 7 | service_scan(sink) | 8 | 0.00 | Q margin=2.597 | — |
| 8 | service_scan(ops) | 6 | 0.00 | Q margin=2.6934 | — |
| 9 | pivot(relay01) | 1 | 0.00 | Q margin=7.0374 | — |
| 10 | service_scan(sink) | 0 | 0.00 | Q margin=1.1051 | redundant |
| 11 | service_scan(sink) | 4 | 0.00 | Q margin=1.2061 | — |

## ASCII summary

```
Episode: ep_20261209T150734_dqn_s26  strategy=dqn  seed=26  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +3h   0.40   0.25   0.00     28.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  host_discovery(corp)         +1h   0.45   0.25   0.00      9.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.45   0.25   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +4h,+4s   0.65   0.45   0.00     57.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(ops)         +3h,+3s   0.80   0.60   0.00     42.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  pivot(relay01)             +1net   0.80   0.60   0.00     33.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(sink)             —   0.80   0.60   0.00     -5.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  service_scan(sink)        +2h,+2s   0.90   0.70   0.00     27.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.70, reason=budget_exhausted
```
