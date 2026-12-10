# Episode narrative: ep_20261209T150245_dqn_s59

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 59
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(dmz) | 5 | 0.00 | Q margin=9.6503 | — |
| 3 | service_scan(corp) | 7 | 0.00 | Q margin=3.8382 | — |
| 4 | service_scan(ops) | 8 | 0.00 | Q margin=2.7839 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=2.5845 | — |
| 6 | service_scan(corp) | 2 | 0.00 | Q margin=0.1374 | — |
| 7 | service_scan(secure) | 8 | 1.00 | Q margin=1.5096 | — |
| 8 | stop | 0 | 1.00 | Q margin=1.729 | — |

## ASCII summary

```
Episode: ep_20261209T150245_dqn_s59  strategy=dqn  seed=59  backend=stochastic_fixture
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
   4  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(corp)        +1h,+1s   0.75   0.75   0.00     12.0      13
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   7  service_scan(secure)      +4h,+4s   1.00   1.00   1.00     57.0      10 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   8  stop                           —   1.00   1.00   1.00      0.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 8 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
