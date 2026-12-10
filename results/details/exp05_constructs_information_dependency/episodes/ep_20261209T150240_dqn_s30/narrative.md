# Episode narrative: ep_20261209T150240_dqn_s30

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 30
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 5 | 0.00 | Q margin=3.785 | — |
| 3 | host_discovery(corp) | 2 | 0.00 | Q margin=2.8891 | — |
| 4 | service_scan(ops) | 8 | 0.00 | Q margin=3.2649 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=0.3065 | — |
| 6 | service_scan(secure) | 8 | 1.00 | Q margin=0.3685 | — |
| 7 | stop | 0 | 1.00 | Q margin=0.4274 | — |

## ASCII summary

```
Episode: ep_20261209T150240_dqn_s30  strategy=dqn  seed=30  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   2  service_scan(corp)        +2h,+2s,+1net   0.38   0.38   0.00     42.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   3  host_discovery(corp)         +2h   0.50   0.38   0.00     19.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  service_scan(ops)         +4h,+4s   0.75   0.62   0.00     57.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.75   0.62   0.00     33.0      18
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(secure)      +4h,+4s   1.00   0.88   1.00     57.0      15 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   7  stop                           —   1.00   0.88   1.00      0.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 7 steps, critical=1.00, service=0.88, reason=stop
Critical discovered at step 6
```
