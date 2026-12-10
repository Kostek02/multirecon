# Episode narrative: ep_20261209T150236_dqn_s2

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 2
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(dmz) | 3 | 0.00 | Q margin=11.4578 | — |
| 3 | service_scan(corp) | 5 | 0.00 | Q margin=3.8382 | — |
| 4 | host_discovery(corp) | 2 | 0.00 | Q margin=1.085 | — |
| 5 | service_scan(ops) | 6 | 0.00 | Q margin=4.134 | — |
| 6 | service_scan(ops) | 2 | 0.00 | Q margin=1.6537 | — |
| 7 | pivot(bastion01) | 1 | 0.00 | Q margin=5.5668 | — |
| 8 | service_scan(secure) | 6 | 1.00 | Q margin=2.0047 | — |
| 9 | service_scan(secure) | 2 | 1.00 | Q margin=1.4895 | — |
| 10 | stop | 0 | 1.00 | Q margin=0.2702 | — |

## ASCII summary

```
Episode: ep_20261209T150236_dqn_s2  strategy=dqn  seed=2  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.19   0.19   0.00     42.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=27
   2  service_scan(dmz)         +1h,+1s,+1net   0.25   0.25   0.00     27.0      24
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   3  service_scan(corp)        +2h,+2s,+1net   0.38   0.38   0.00     42.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=1
   4  host_discovery(corp)         +2h   0.50   0.38   0.00     19.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  service_scan(ops)         +3h,+3s   0.69   0.56   0.00     42.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=1
   6  service_scan(ops)         +1h,+1s   0.75   0.62   0.00     12.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=2
   7  pivot(bastion01)           +1net   0.75   0.62   0.00     33.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(secure)      +3h,+3s   0.94   0.81   1.00     42.0       9 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   9  service_scan(secure)      +1h,+1s   1.00   0.88   1.00     12.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  stop                           —   1.00   0.88   1.00      0.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=2

Finished: 10 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 8
```
