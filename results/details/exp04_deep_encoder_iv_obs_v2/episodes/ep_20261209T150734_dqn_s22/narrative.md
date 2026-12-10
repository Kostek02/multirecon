# Episode narrative: ep_20261209T150734_dqn_s22

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 6 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=1.7393 | redundant |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=1.9111 | — |
| 6 | pivot(jump01) | 1 | 0.00 | Q margin=22.2474 | — |
| 7 | host_discovery(corp) | 3 | 0.00 | Q margin=1.4238 | — |
| 8 | host_discovery(corp) | 2 | 0.00 | Q margin=3.15 | — |
| 9 | pivot(bridge01) | 1 | 0.00 | Q margin=15.8114 | — |
| 10 | service_scan(ops) | 6 | 0.00 | Q margin=2.0087 | — |
| 11 | pivot(relay01) | 1 | 0.00 | Q margin=4.6016 | — |
| 12 | service_scan(sink) | 6 | 0.00 | Q margin=3.5132 | — |
| 13 | host_discovery(dc) | 1 | 1.00 | Q margin=0.3841 | — |
| 14 | host_discovery(dc) | 0 | 1.00 | Q margin=5.4865 | redundant |

## ASCII summary

```
Episode: ep_20261209T150734_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +3h,+3s   0.35   0.35   0.00     42.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.35   0.35   0.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.40   0.35   0.00      9.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(jump01)              +1net   0.40   0.35   0.00     33.0      14
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  host_discovery(corp)         +3h   0.55   0.35   0.00     29.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   8  host_discovery(corp)         +2h   0.65   0.35   0.00     19.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  pivot(bridge01)            +1net   0.65   0.35   0.00     33.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
  10  service_scan(ops)         +3h,+3s   0.80   0.50   0.00     42.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  11  pivot(relay01)             +1net   0.80   0.50   0.00     33.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  12  service_scan(sink)        +3h,+3s   0.95   0.65   0.00     42.0       2
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  13  host_discovery(dc)           +1h   1.00   0.65   1.00      9.0       1 *crit*
      valid_actions=11
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
  14  host_discovery(dc)             —   1.00   0.65   1.00     -3.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 14 steps, critical=1.00, service=0.65, reason=budget_exhausted
Critical discovered at step 13
```
