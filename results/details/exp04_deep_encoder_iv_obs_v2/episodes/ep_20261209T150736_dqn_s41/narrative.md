# Episode narrative: ep_20261209T150736_dqn_s41

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 41
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 12 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=2.2305 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=20.9863 | — |
| 6 | host_discovery(corp) | 4 | 0.00 | Q margin=2.9233 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=4.9235 | — |
| 8 | service_scan(corp) | 4 | 0.00 | Q margin=3.1892 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=3.953 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=12.9489 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=1.8757 | — |
| 12 | stop | 0 | 1.00 | Q margin=0.1716 | — |

## ASCII summary

```
Episode: ep_20261209T150736_dqn_s41  strategy=dqn  seed=41  backend=stochastic_fixture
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
   3  service_scan(sink)        +6h,+6s   0.50   0.50   0.00     87.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.55   0.50   0.00      9.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.55   0.50   0.00     33.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(corp)         +4h   0.75   0.50   0.00     39.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.75   0.50   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(corp)        +1h,+3s   0.80   0.65   0.00     22.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(ops)         +2h,+2s   0.90   0.75   0.00     27.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.90   0.75   0.00     33.0       4
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(dc)          +1h,+1s   0.95   0.80   1.00     12.0       1 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  12  stop                           —   0.95   0.80   1.00      0.0       1
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 12 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 11
```
