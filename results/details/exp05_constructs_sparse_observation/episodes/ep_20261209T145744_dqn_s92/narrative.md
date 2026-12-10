# Episode narrative: ep_20261209T145744_dqn_s92

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 92
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=1.8859 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=1.9585 | redundant |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=1.9814 | redundant |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=2.0935 | — |
| 5 | service_scan(dmz) | 4 | 0.00 | Q margin=1.5051 | — |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=21.656 | redundant |

## ASCII summary

```
Episode: ep_20261209T145744_dqn_s92  strategy=dqn  seed=92  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)              —   0.00   0.00   0.00     -5.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  service_scan(dmz)         +2h,+2s   0.75   0.75   0.00     27.0       1
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       0
      valid_actions=2
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 6 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
