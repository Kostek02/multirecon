# Episode narrative: ep_20261209T150237_dqn_s8

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 8
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(dmz) | 3 | 0.00 | Q margin=11.4578 | — |
| 3 | service_scan(corp) | 9 | 0.00 | Q margin=3.8382 | — |
| 4 | service_scan(ops) | 6 | 0.00 | Q margin=4.9845 | — |
| 5 | service_scan(ops) | 2 | 0.00 | Q margin=3.1655 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=5.3802 | — |
| 7 | service_scan(secure) | 6 | 1.00 | Q margin=1.5096 | — |
| 8 | service_scan(secure) | 2 | 1.00 | Q margin=1.8338 | — |
| 9 | stop | 0 | 1.00 | Q margin=2.6011 | — |

## ASCII summary

```
Episode: ep_20261209T150237_dqn_s8  strategy=dqn  seed=8  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.19   0.19   0.00     42.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=1
   2  service_scan(dmz)         +1h,+1s,+1net   0.25   0.25   0.00     27.0      24
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=1
   3  service_scan(corp)        +4h,+4s,+1net   0.50   0.50   0.00     72.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=1
   4  service_scan(ops)         +3h,+3s   0.69   0.69   0.00     42.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  service_scan(ops)         +1h,+1s   0.75   0.75   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=7
   6  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(secure)      +3h,+3s   0.94   0.94   1.00     42.0      10 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   8  service_scan(secure)      +1h,+1s   1.00   1.00   1.00     12.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  stop                           —   1.00   1.00   1.00      0.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 9 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
