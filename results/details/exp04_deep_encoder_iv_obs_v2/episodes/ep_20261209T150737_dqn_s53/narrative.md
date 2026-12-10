# Episode narrative: ep_20261209T150737_dqn_s53

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 53
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=12.1521 | — |
| 4 | subnet_discovery(corp) | 3 | 0.00 | Q margin=0.568 | — |
| 5 | host_discovery(corp) | 2 | 0.00 | Q margin=0.1324 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.8818 | — |
| 7 | service_scan(sink) | 10 | 0.00 | Q margin=2.7076 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=2.9096 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=4.0149 | — |
| 10 | service_scan(ops) | 2 | 0.00 | Q margin=5.514 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=17.8036 | — |

## ASCII summary

```
Episode: ep_20261209T150737_dqn_s53  strategy=dqn  seed=53  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.15   0.15   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +3h   0.30   0.15   0.00     28.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  host_discovery(corp)         +2h   0.40   0.15   0.00     19.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.40   0.15   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +5h,+5s   0.65   0.40   0.00     72.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   8  service_scan(corp)           +5s   0.65   0.65   0.00     22.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +2h,+2s   0.75   0.75   0.00     27.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(ops)         +1h,+1s   0.80   0.80   0.00     12.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.80   0.80   0.00     33.0       0
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1

Finished: 11 steps, critical=0.00, service=0.80, reason=budget_exhausted
```
