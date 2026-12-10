# Episode narrative: ep_20261209T150738_dqn_s60

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 60
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0655 | — |
| 4 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.568 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=4.1042 | — |
| 6 | service_scan(sink) | 0 | 0.00 | Q margin=3.156 | redundant |
| 7 | service_scan(sink) | 12 | 0.00 | Q margin=3.4267 | — |
| 8 | service_scan(corp) | 6 | 0.00 | Q margin=4.8158 | — |
| 9 | service_scan(ops) | 2 | 0.00 | Q margin=3.0633 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=2.6691 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=4.8881 | — |

## ASCII summary

```
Episode: ep_20261209T150738_dqn_s60  strategy=dqn  seed=60  backend=stochastic_fixture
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
   6  service_scan(sink)             —   0.45   0.25   0.00     -5.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(sink)        +6h,+6s   0.75   0.55   0.00     87.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  service_scan(corp)        +1h,+5s   0.80   0.80   0.00     32.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(ops)         +1h,+1s   0.85   0.85   0.00     12.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.85   0.85   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(dc)           +1h   0.90   0.85   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 11
```
