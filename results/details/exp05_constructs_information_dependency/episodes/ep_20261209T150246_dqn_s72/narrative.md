# Episode narrative: ep_20261209T150246_dqn_s72

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 72
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=6.4393 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=3.7148 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=2.9042 | — |
| 5 | service_scan(secure) | 8 | 1.00 | Q margin=1.147 | — |
| 6 | service_scan(dmz) | 0 | 1.00 | Q margin=1.0438 | redundant |
| 7 | service_scan(dmz) | 0 | 1.00 | Q margin=1.749 | redundant |
| 8 | service_scan(dmz) | 2 | 1.00 | Q margin=2.6133 | — |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.7381 | redundant |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=1.1744 | redundant |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.9642 | redundant |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.3045 | redundant |
| 13 | host_discovery(corp) | 1 | 1.00 | Q margin=0.306 | — |
| 14 | stop | 0 | 1.00 | Q margin=2.6157 | — |

## ASCII summary

```
Episode: ep_20261209T150246_dqn_s72  strategy=dqn  seed=72  backend=stochastic_fixture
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
   5  service_scan(secure)      +4h,+4s   0.88   0.88   1.00     57.0      16 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   6  service_scan(dmz)              —   0.88   0.88   1.00     -5.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(dmz)              —   0.88   0.88   1.00     -5.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(dmz)         +1h,+1s   0.94   0.94   1.00     12.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(corp)         +1h   1.00   0.94   1.00      9.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  14  stop                           —   1.00   0.94   1.00      0.0       2
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=9

Finished: 14 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 5
```
