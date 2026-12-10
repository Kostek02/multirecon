# Episode narrative: ep_20261209T150244_dqn_s52

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 52
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 7 | 0.00 | Q margin=3.3167 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=1.274 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=1.8187 | — |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.8933 | redundant |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.634 | redundant |
| 7 | host_discovery(secure) | 4 | 1.00 | Q margin=0.3319 | — |
| 8 | host_discovery(corp) | 1 | 1.00 | Q margin=1.0351 | — |
| 9 | service_scan(dmz) | 2 | 1.00 | Q margin=0.997 | — |
| 10 | service_scan(secure) | 4 | 1.00 | Q margin=3.0143 | — |
| 11 | stop | 0 | 1.00 | Q margin=2.4364 | — |

## ASCII summary

```
Episode: ep_20261209T150244_dqn_s52  strategy=dqn  seed=52  backend=stochastic_fixture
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
   5  host_discovery(dmz)            —   0.62   0.62   0.00     -3.0      18
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.62   0.62   0.00     -3.0      17
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(secure)       +4h   0.88   0.62   1.00     39.0      16 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      scan_duration_ms=0
   8  host_discovery(corp)         +1h   0.94   0.62   1.00      9.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  service_scan(dmz)         +1h,+1s   1.00   0.69   1.00     12.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  service_scan(secure)         +4s   1.00   0.94   1.00     17.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  11  stop                           —   1.00   0.94   1.00      0.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=4

Finished: 11 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 7
```
