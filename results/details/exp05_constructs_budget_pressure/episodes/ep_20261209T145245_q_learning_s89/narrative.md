# Episode narrative: ep_20261209T145245_q_learning_s89

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Seed:** 89
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=37.8223 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=37.8316 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=1.7169 | — |
| 4 | stop | 0 | 0.00 | Q margin=2.8725 | — |

## ASCII summary

```
Episode: ep_20261209T145245_q_learning_s89  strategy=q_learning  seed=89  backend=stochastic_fixture
Scenario: budget_pressure_v1  sha256=67f98e66b51a…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.4929 margin=37.8223
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.50   0.50   0.00     -5.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=37.8316 margin=37.8316
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+1s   0.75   0.75   0.00     12.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=1.7169 margin=1.7169
      scan_duration_ms=0
   4  stop                           —   0.75   0.75   0.00      0.0       4
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=2.8725 margin=2.8725

Finished: 4 steps, critical=0.00, service=0.75, reason=stop
```
