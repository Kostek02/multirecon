# Episode narrative: ep_20261209T150742_dqn_s96

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=17.9093 | — |
| 4 | subnet_discovery(corp) | 5 | 0.00 | Q margin=0.3811 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=5.0763 | — |
| 6 | service_scan(sink) | 0 | 0.00 | Q margin=3.6022 | redundant |
| 7 | service_scan(sink) | 8 | 0.00 | Q margin=3.4012 | — |
| 8 | service_scan(corp) | 5 | 0.00 | Q margin=0.2719 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=3.0878 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=16.3211 | — |
| 11 | host_discovery(dc) | 1 | 1.00 | Q margin=6.1078 | — |

## ASCII summary

```
Episode: ep_20261209T150742_dqn_s96  strategy=dqn  seed=96  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +5h   0.45   0.20   0.00     48.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.45   0.20   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(sink)             —   0.45   0.20   0.00     -5.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(sink)        +4h,+4s   0.65   0.40   0.00     57.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(corp)           +5s   0.65   0.65   0.00     22.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.80   0.80   0.00     42.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.80   0.80   0.00     33.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(dc)           +1h   0.85   0.80   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 11
```
