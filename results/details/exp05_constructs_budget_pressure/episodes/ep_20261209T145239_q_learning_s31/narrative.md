# Episode narrative: ep_20261209T145239_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=37.8223 | redundant |
| 2 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=3.7356 | — |
| 3 | host_discovery(dmz) | 0 | 0.00 | Q margin=2.9498 | redundant |
| 4 | service_scan(dmz) | 5 | 0.00 | Q margin=11.7933 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=16.5164 | — |
| 6 | host_discovery(internal) | 1 | 1.00 | Q margin=3.1522 | — |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145239_q_learning_s31  strategy=q_learning  seed=31  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  subnet_discovery(dmz)        +1h   0.25   0.00   0.00      8.0       8
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.7356 margin=3.7356
      scan_duration_ms=0
   3  host_discovery(dmz)            —   0.25   0.00   0.00     -3.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=2.9498 margin=2.9498
      scan_duration_ms=0
   4  service_scan(dmz)         +2h,+3s   0.75   0.75   0.00     32.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=11.7933 margin=11.7933
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.75   0.75   0.00     33.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=16.5164 margin=16.5164
   6  host_discovery(internal)     +1h   1.00   0.75   1.00      9.0       1 *crit*
      valid_actions=5
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=3.9522 margin=3.1522
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   0.75   1.00     14.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 7 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 6
```
