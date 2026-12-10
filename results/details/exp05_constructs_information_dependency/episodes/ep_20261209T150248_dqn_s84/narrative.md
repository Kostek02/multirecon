# Episode narrative: ep_20261209T150248_dqn_s84

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 84
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(dmz) | 5 | 0.00 | Q margin=11.0365 | — |
| 3 | service_scan(corp) | 7 | 0.00 | Q margin=3.8382 | — |
| 4 | service_scan(ops) | 6 | 0.00 | Q margin=7.9548 | — |
| 5 | service_scan(ops) | 2 | 0.00 | Q margin=2.7421 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=6.3931 | — |
| 7 | service_scan(secure) | 8 | 1.00 | Q margin=2.0262 | — |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.4641 | redundant |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.5763 | redundant |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.8871 | redundant |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=1.1484 | redundant |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.7141 | redundant |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.047 | redundant |
| 14 | host_discovery(corp) | 1 | 1.00 | Q margin=0.2209 | — |
| 15 | stop | 0 | 1.00 | Q margin=1.7869 | — |

## ASCII summary

```
Episode: ep_20261209T150248_dqn_s84  strategy=dqn  seed=84  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.12   0.12   0.00     27.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  service_scan(dmz)         +2h,+2s,+1net   0.25   0.25   0.00     42.0      24
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   3  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   4  service_scan(ops)         +3h,+3s   0.62   0.62   0.00     42.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  service_scan(ops)         +1h,+1s   0.69   0.69   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(secure)      +4h,+4s   0.94   0.94   1.00     57.0      10 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  host_discovery(corp)         +1h   1.00   0.94   1.00      9.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  15  stop                           —   1.00   0.94   1.00      0.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=8

Finished: 15 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 7
```
