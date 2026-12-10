# Episode narrative: ep_20261209T150242_dqn_s41

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 41
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 9 | 0.00 | Q margin=3.2889 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=2.8453 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.0493 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=2.8705 | — |
| 6 | service_scan(secure) | 8 | 1.00 | Q margin=0.5803 | — |
| 7 | service_scan(dmz) | 0 | 1.00 | Q margin=0.8482 | redundant |
| 8 | service_scan(dmz) | 0 | 1.00 | Q margin=0.5241 | redundant |
| 9 | service_scan(dmz) | 1 | 1.00 | Q margin=0.2492 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.9915 | — |

## ASCII summary

```
Episode: ep_20261209T150242_dqn_s41  strategy=dqn  seed=41  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   2  service_scan(corp)        +4h,+4s,+1net   0.44   0.44   0.00     72.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   3  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.75   0.69   0.00      9.0      20
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.75   0.69   0.00     33.0      18
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(secure)      +4h,+4s   1.00   0.94   1.00     57.0      15 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   7  service_scan(dmz)              —   1.00   0.94   1.00     -5.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(dmz)              —   1.00   0.94   1.00     -5.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(dmz)            +1s   1.00   1.00   1.00      2.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=4

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 6
```
