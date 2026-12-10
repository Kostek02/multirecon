# Episode narrative: ep_20261209T150239_dqn_s27

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 27
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=6.4393 | — |
| 3 | service_scan(ops) | 6 | 0.00 | Q margin=2.3319 | — |
| 4 | service_scan(dmz) | 0 | 0.00 | Q margin=1.9626 | redundant |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=0.4359 | — |
| 6 | service_scan(ops) | 2 | 0.00 | Q margin=2.0967 | — |
| 7 | pivot(bastion01) | 1 | 0.00 | Q margin=3.9809 | — |
| 8 | service_scan(corp) | 0 | 0.00 | Q margin=0.5383 | redundant |
| 9 | service_scan(corp) | 2 | 0.00 | Q margin=0.6049 | — |
| 10 | service_scan(secure) | 8 | 1.00 | Q margin=5.9424 | — |
| 11 | stop | 0 | 1.00 | Q margin=4.0322 | — |

## ASCII summary

```
Episode: ep_20261209T150239_dqn_s27  strategy=dqn  seed=27  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   2  service_scan(corp)        +3h,+3s,+1net   0.38   0.38   0.00     57.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   3  service_scan(ops)         +3h,+3s   0.56   0.56   0.00     42.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(dmz)              —   0.56   0.56   0.00     -5.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  service_scan(dmz)         +1h,+1s   0.62   0.62   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  service_scan(ops)         +1h,+1s   0.69   0.69   0.00     12.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(corp)             —   0.69   0.69   0.00     -5.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(corp)        +1h,+1s   0.75   0.75   0.00     12.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  service_scan(secure)      +4h,+4s   1.00   1.00   1.00     57.0       1 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
  11  stop                           —   1.00   1.00   1.00      0.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 11 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 10
```
