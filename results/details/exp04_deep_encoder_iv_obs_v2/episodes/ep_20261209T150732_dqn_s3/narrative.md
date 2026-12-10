# Episode narrative: ep_20261209T150732_dqn_s3

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 3
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0655 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.568 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=3.4047 | — |
| 6 | service_scan(sink) | 10 | 0.00 | Q margin=2.7068 | — |
| 7 | service_scan(corp) | 5 | 0.00 | Q margin=4.4366 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=3.3823 | — |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=1.0952 | redundant |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=1.3012 | — |
| 11 | host_discovery(sink) | 1 | 0.00 | Q margin=1.8419 | — |

## ASCII summary

```
Episode: ep_20261209T150732_dqn_s3  strategy=dqn  seed=3  backend=stochastic_fixture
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
   4  subnet_discovery(corp)       +4h   0.45   0.25   0.00     38.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.45   0.25   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(sink)        +5h,+5s   0.70   0.50   0.00     72.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+4s   0.75   0.70   0.00     27.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   8  service_scan(ops)         +2h,+2s   0.85   0.80   0.00     27.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(ops)              —   0.85   0.80   0.00     -5.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.85   0.80   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(sink)         +1h   0.90   0.80   0.00      9.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.80, reason=budget_exhausted
```
