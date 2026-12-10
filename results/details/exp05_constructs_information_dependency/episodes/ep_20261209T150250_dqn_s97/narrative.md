# Episode narrative: ep_20261209T150250_dqn_s97

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 97
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=3.785 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=1.778 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=2.9543 | — |
| 5 | host_discovery(secure) | 3 | 1.00 | Q margin=0.1688 | — |
| 6 | host_discovery(ops) | 0 | 1.00 | Q margin=0.4108 | redundant |
| 7 | service_scan(secure) | 3 | 1.00 | Q margin=0.2399 | — |
| 8 | host_discovery(corp) | 1 | 1.00 | Q margin=2.885 | — |
| 9 | service_scan(secure) | 2 | 1.00 | Q margin=1.2993 | — |
| 10 | stop | 0 | 1.00 | Q margin=2.0034 | — |

## ASCII summary

```
Episode: ep_20261209T150250_dqn_s97  strategy=dqn  seed=97  backend=stochastic_fixture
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
   5  host_discovery(secure)       +3h   0.88   0.69   1.00     29.0      18 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=3
      scan_duration_ms=0
   6  host_discovery(ops)            —   0.88   0.69   1.00     -3.0      17
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(secure)         +3s   0.88   0.88   1.00     12.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   8  host_discovery(corp)         +1h   0.94   0.88   1.00      9.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  service_scan(secure)      +1h,+1s   1.00   0.94   1.00     12.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  stop                           —   1.00   0.94   1.00      0.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=5

Finished: 10 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 5
```
