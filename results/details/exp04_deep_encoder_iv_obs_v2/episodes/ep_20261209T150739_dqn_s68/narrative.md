# Episode narrative: ep_20261209T150739_dqn_s68

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=12.9227 | — |
| 3 | service_scan(sink) | 8 | 0.00 | Q margin=1.8536 | — |
| 4 | host_discovery(dmz) | 2 | 0.00 | Q margin=2.2306 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=20.9235 | — |
| 6 | host_discovery(corp) | 5 | 0.00 | Q margin=2.4276 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=12.4312 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=0.1943 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=3.3783 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=12.784 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=1.7861 | — |
| 12 | host_discovery(dc) | 0 | 1.00 | Q margin=0.8418 | redundant |

## ASCII summary

```
Episode: ep_20261209T150739_dqn_s68  strategy=dqn  seed=68  backend=stochastic_fixture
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
   3  service_scan(sink)        +4h,+4s   0.35   0.35   0.00     57.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  host_discovery(dmz)          +2h   0.45   0.35   0.00     19.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.45   0.35   0.00     33.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(corp)         +5h   0.70   0.35   0.00     49.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.70   0.35   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(corp)           +5s   0.70   0.60   0.00     22.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.85   0.75   0.00     42.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.85   0.75   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(dc)          +1h,+1s   0.90   0.80   1.00     12.0       1 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  12  host_discovery(dc)             —   0.90   0.80   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 11
```
