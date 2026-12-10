# Episode narrative: ep_20261209T150237_dqn_s14

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 14
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 9 | 0.00 | Q margin=3.2889 | — |
| 3 | service_scan(ops) | 6 | 0.00 | Q margin=2.8453 | — |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=0.5894 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=1.0478 | — |
| 6 | service_scan(secure) | 6 | 1.00 | Q margin=0.9326 | — |
| 7 | service_scan(ops) | 2 | 1.00 | Q margin=3.7061 | — |
| 8 | service_scan(secure) | 0 | 1.00 | Q margin=2.2002 | redundant |
| 9 | service_scan(secure) | 2 | 1.00 | Q margin=2.0376 | — |
| 10 | stop | 0 | 1.00 | Q margin=3.4919 | — |

## ASCII summary

```
Episode: ep_20261209T150237_dqn_s14  strategy=dqn  seed=14  backend=stochastic_fixture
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
   3  service_scan(ops)         +3h,+3s   0.62   0.62   0.00     42.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.69   0.69   0.00     12.0      18
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(secure)      +3h,+3s   0.88   0.88   1.00     42.0      13 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   7  service_scan(ops)         +1h,+1s   0.94   0.94   1.00     12.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   8  service_scan(secure)           —   0.94   0.94   1.00     -5.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(secure)      +1h,+1s   1.00   1.00   1.00     12.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  stop                           —   1.00   1.00   1.00      0.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=4

Finished: 10 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 6
```
