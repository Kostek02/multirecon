# Episode narrative: ep_20261209T150239_dqn_s22

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 5 | 0.00 | Q margin=3.2889 | — |
| 3 | host_discovery(corp) | 2 | 0.00 | Q margin=2.3478 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.2896 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=4.431 | — |
| 6 | service_scan(ops) | 2 | 0.00 | Q margin=1.5794 | — |
| 7 | pivot(bastion01) | 1 | 0.00 | Q margin=3.1907 | — |
| 8 | service_scan(secure) | 8 | 1.00 | Q margin=1.4978 | — |
| 9 | service_scan(corp) | 1 | 1.00 | Q margin=0.8458 | — |
| 10 | service_scan(corp) | 1 | 1.00 | Q margin=0.5737 | — |
| 11 | stop | 0 | 1.00 | Q margin=0.9766 | — |

## ASCII summary

```
Episode: ep_20261209T150239_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   2  service_scan(corp)        +2h,+2s,+1net   0.31   0.31   0.00     42.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   3  host_discovery(corp)         +2h   0.44   0.31   0.00     19.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.50   0.31   0.00      9.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  service_scan(ops)         +3h,+3s   0.69   0.50   0.00     42.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  service_scan(ops)         +1h,+1s   0.75   0.56   0.00     12.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  pivot(bastion01)           +1net   0.75   0.56   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(secure)      +4h,+4s   1.00   0.81   1.00     57.0      11 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   9  service_scan(corp)           +1s   1.00   0.88   1.00      2.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  service_scan(corp)           +1s   1.00   0.94   1.00      2.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  11  stop                           —   1.00   0.94   1.00      0.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 11 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 8
```
