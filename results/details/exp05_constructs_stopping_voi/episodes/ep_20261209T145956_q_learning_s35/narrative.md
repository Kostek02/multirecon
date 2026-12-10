# Episode narrative: ep_20261209T145956_q_learning_s35

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=40.8647 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=34.6994 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=11.3688 | — |
| 4 | subnet_discovery(internal) | 0 | 1.00 | Q margin=9.0266 | redundant |
| 5 | service_scan(dmz) | 2 | 1.00 | Q margin=7.8592 | — |
| 6 | subnet_discovery(internal) | 2 | 1.00 | Q margin=9.1317 | — |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145956_q_learning_s35  strategy=q_learning  seed=35  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=76.7428 margin=40.8647
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=36.4497 margin=34.6994
   3  service_scan(internal)    +1h,+1s   0.60   0.60   1.00     12.0       8 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=12.4114 margin=11.3688
      scan_duration_ms=0
   4  subnet_discovery(internal)       —   0.60   0.60   1.00     -4.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=10.3998 margin=9.0266
      scan_duration_ms=0
   5  service_scan(dmz)         +1h,+1s   0.80   0.80   1.00     12.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.8592 margin=7.8592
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
Critical discovered at step 3
```
