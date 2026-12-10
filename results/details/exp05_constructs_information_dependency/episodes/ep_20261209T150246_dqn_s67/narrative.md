# Episode narrative: ep_20261209T150246_dqn_s67

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 67
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 5 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 6 | 0.00 | Q margin=1.7713 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.7489 | — |
| 4 | service_scan(corp) | 3 | 0.00 | Q margin=2.6028 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=3.1252 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=2.7215 | — |
| 7 | service_scan(dmz) | 3 | 0.00 | Q margin=0.2256 | — |
| 8 | service_scan(ops) | 2 | 0.00 | Q margin=1.766 | — |
| 9 | service_scan(secure) | 8 | 1.00 | Q margin=3.0024 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.9915 | — |

## ASCII summary

```
Episode: ep_20261209T150246_dqn_s67  strategy=dqn  seed=67  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s,+1net   0.12   0.12   0.00     42.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   2  service_scan(corp)        +3h,+3s   0.31   0.31   0.00     42.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   3  host_discovery(dmz)          +1h   0.38   0.31   0.00      9.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  service_scan(corp)        +1h,+1s,+1net   0.44   0.38   0.00     27.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  service_scan(ops)         +3h,+3s   0.62   0.56   0.00     42.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.62   0.56   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(dmz)         +1h,+2s   0.69   0.69   0.00     17.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   8  service_scan(ops)         +1h,+1s   0.75   0.75   0.00     12.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  service_scan(secure)      +4h,+4s   1.00   1.00   1.00     57.0       6 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 9
```
