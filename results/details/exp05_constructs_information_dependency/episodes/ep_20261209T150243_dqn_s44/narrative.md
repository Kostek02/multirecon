# Episode narrative: ep_20261209T150243_dqn_s44

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 44
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 0 | 0.00 | Q margin=6.4393 | redundant |
| 3 | service_scan(corp) | 7 | 0.00 | Q margin=5.8721 | — |
| 4 | service_scan(ops) | 8 | 0.00 | Q margin=0.5555 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=3.7501 | — |
| 6 | service_scan(secure) | 6 | 1.00 | Q margin=0.8584 | — |
| 7 | host_discovery(corp) | 1 | 1.00 | Q margin=1.3261 | — |
| 8 | host_discovery(dmz) | 1 | 1.00 | Q margin=1.0667 | — |
| 9 | service_scan(secure) | 2 | 1.00 | Q margin=0.4258 | — |
| 10 | service_scan(dmz) | 1 | 1.00 | Q margin=0.5652 | — |
| 11 | stop | 0 | 1.00 | Q margin=3.5286 | — |

## ASCII summary

```
Episode: ep_20261209T150243_dqn_s44  strategy=dqn  seed=44  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   2  service_scan(corp)             —   0.19   0.19   0.00     -5.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(corp)        +3h,+3s,+1net   0.38   0.38   0.00     57.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   4  service_scan(ops)         +4h,+4s   0.62   0.62   0.00     57.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.62   0.62   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(secure)      +3h,+3s   0.81   0.81   1.00     42.0      13 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   7  host_discovery(corp)         +1h   0.88   0.81   1.00      9.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  host_discovery(dmz)          +1h   0.94   0.81   1.00      9.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  service_scan(secure)      +1h,+1s   1.00   0.88   1.00     12.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  service_scan(dmz)            +1s   1.00   0.94   1.00      2.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  stop                           —   1.00   0.94   1.00      0.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=5

Finished: 11 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 6
```
