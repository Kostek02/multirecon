# Episode narrative: ep_20261209T150248_dqn_s82

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 82
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=3.2889 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=0.5647 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=1.3703 | — |
| 5 | host_discovery(secure) | 4 | 1.00 | Q margin=1.1023 | — |
| 6 | subnet_discovery(dmz) | 1 | 1.00 | Q margin=1.2426 | — |
| 7 | service_scan(secure) | 3 | 1.00 | Q margin=0.9157 | — |
| 8 | host_discovery(corp) | 1 | 1.00 | Q margin=1.7083 | — |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.6066 | redundant |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.3029 | redundant |
| 11 | service_scan(secure) | 1 | 1.00 | Q margin=0.3062 | — |
| 12 | stop | 0 | 1.00 | Q margin=1.0762 | — |

## ASCII summary

```
Episode: ep_20261209T150248_dqn_s82  strategy=dqn  seed=82  backend=stochastic_fixture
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
   3  service_scan(ops)         +4h,+4s   0.62   0.62   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  pivot(bastion01)           +1net   0.62   0.62   0.00     33.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(secure)       +4h   0.88   0.62   1.00     39.0      18 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      scan_duration_ms=0
   6  subnet_discovery(dmz)        +1h   0.94   0.62   1.00      8.0      16
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  service_scan(secure)         +3s   0.94   0.81   1.00     12.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   8  host_discovery(corp)         +1h   1.00   0.81   1.00      9.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.81   1.00     -3.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.81   1.00     -3.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  service_scan(secure)         +1s   1.00   0.88   1.00      2.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  12  stop                           —   1.00   0.88   1.00      0.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=7

Finished: 12 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 5
```
