# Episode narrative: ep_20261209T150247_dqn_s74

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 74
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=3.785 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=2.0958 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=1.4969 | — |
| 5 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0533 | redundant |
| 6 | service_scan(corp) | 0 | 0.00 | Q margin=0.0455 | redundant |
| 7 | service_scan(corp) | 2 | 0.00 | Q margin=0.255 | — |
| 8 | service_scan(secure) | 6 | 1.00 | Q margin=2.0814 | — |
| 9 | service_scan(secure) | 2 | 1.00 | Q margin=0.8369 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.9915 | — |

## ASCII summary

```
Episode: ep_20261209T150247_dqn_s74  strategy=dqn  seed=74  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   2  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   3  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(corp)           —   0.69   0.69   0.00     -3.0      18
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(corp)             —   0.69   0.69   0.00     -5.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(corp)        +1h,+1s   0.75   0.75   0.00     12.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  service_scan(secure)      +3h,+3s   0.94   0.94   1.00     42.0       9 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   9  service_scan(secure)      +1h,+1s   1.00   1.00   1.00     12.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 8
```
