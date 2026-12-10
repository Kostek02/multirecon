# Episode narrative: ep_20261209T150732_dqn_s5

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 5
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=10.332 | — |
| 3 | service_scan(sink) | 10 | 0.00 | Q margin=1.4523 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=2.2305 | redundant |
| 5 | host_discovery(dmz) | 2 | 0.00 | Q margin=2.2305 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=22.6037 | — |
| 7 | host_discovery(corp) | 4 | 0.00 | Q margin=2.6277 | — |
| 8 | pivot(bridge01) | 1 | 0.00 | Q margin=10.7023 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=2.265 | — |
| 10 | service_scan(ops) | 2 | 0.00 | Q margin=1.9261 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=5.7638 | — |
| 12 | service_scan(corp) | 6 | 0.00 | Q margin=2.7822 | — |

## ASCII summary

```
Episode: ep_20261209T150732_dqn_s5  strategy=dqn  seed=5  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +5h,+5s   0.40   0.40   0.00     72.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.40   0.40   0.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(dmz)          +2h   0.50   0.40   0.00     19.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.50   0.40   0.00     33.0      14
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  host_discovery(corp)         +4h   0.70   0.40   0.00     39.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  pivot(bridge01)            +1net   0.70   0.40   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)         +2h,+2s   0.80   0.50   0.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  service_scan(ops)         +1h,+1s   0.85   0.55   0.00     12.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.85   0.55   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(corp)        +1h,+5s   0.90   0.80   0.00     32.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0

Finished: 12 steps, critical=0.00, service=0.80, reason=budget_exhausted
```
