# Episode narrative: ep_20261209T145957_q_learning_s53

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 53
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=40.8647 | — |
| 2 | subnet_discovery(dmz) | 1 | 0.00 | Q margin=25.8147 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=33.5659 | — |
| 4 | service_scan(dmz) | 1 | 0.00 | Q margin=5.3963 | — |
| 5 | service_scan(internal) | 2 | 1.00 | Q margin=9.6272 | — |
| 6 | subnet_discovery(internal) | 2 | 1.00 | Q margin=9.1317 | — |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145957_q_learning_s53  strategy=q_learning  seed=53  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=76.7428 margin=40.8647
      scan_duration_ms=0
   2  subnet_discovery(dmz)        +1h   0.60   0.40   0.00      8.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=29.1147 margin=25.8147
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.60   0.40   0.00     33.0       9
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=33.5659 margin=33.5659
   4  service_scan(dmz)            +1s   0.60   0.60   0.00      2.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=5.3963 margin=5.3963
      scan_duration_ms=0
   5  service_scan(internal)    +1h,+1s   0.80   0.80   1.00     12.0       3 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=10.9272 margin=9.6272
      scan_duration_ms=0
   6  subnet_discovery(internal)  +1h,+1s   1.00   1.00   1.00     13.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=9.3663 margin=9.1317
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   1.00   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 7 steps, critical=1.00, service=1.00, reason=budget_exhausted
Critical discovered at step 5
```
