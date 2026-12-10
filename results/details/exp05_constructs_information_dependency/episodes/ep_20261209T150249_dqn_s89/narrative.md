# Episode narrative: ep_20261209T150249_dqn_s89

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 89
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 5 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 6 | 0.00 | Q margin=1.7713 | — |
| 3 | host_discovery(dmz) | 2 | 0.00 | Q margin=0.7489 | — |
| 4 | service_scan(corp) | 3 | 0.00 | Q margin=6.7485 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=5.451 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=1.512 | — |
| 7 | service_scan(dmz) | 2 | 0.00 | Q margin=1.7161 | — |
| 8 | service_scan(secure) | 8 | 1.00 | Q margin=2.0581 | — |
| 9 | service_scan(ops) | 0 | 1.00 | Q margin=1.2055 | redundant |
| 10 | service_scan(ops) | 2 | 1.00 | Q margin=1.4113 | — |
| 11 | stop | 0 | 1.00 | Q margin=3.6867 | — |

## ASCII summary

```
Episode: ep_20261209T150249_dqn_s89  strategy=dqn  seed=89  backend=stochastic_fixture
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
   3  host_discovery(dmz)          +2h   0.44   0.31   0.00     19.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  service_scan(corp)        +1h,+1s,+1net   0.50   0.38   0.00     27.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  service_scan(ops)         +3h,+3s   0.69   0.56   0.00     42.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.69   0.56   0.00     33.0      15
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(dmz)            +2s   0.69   0.69   0.00      7.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  service_scan(secure)      +4h,+4s   0.94   0.94   1.00     57.0       9 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   9  service_scan(ops)              —   0.94   0.94   1.00     -5.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(ops)         +1h,+1s   1.00   1.00   1.00     12.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  stop                           —   1.00   1.00   1.00      0.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 11 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 8
```
