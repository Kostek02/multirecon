# Episode narrative: ep_20261209T145509_dqn_s23

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=0.1346 | — |
| 3 | host_discovery(dmz) | 2 | 0.00 | Q margin=1.3206 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.8327 | — |
| 5 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.5272 | redundant |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.2677 | redundant |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=0.2484 | — |
| 8 | host_discovery(honeypot) | 1 | 1.00 | Q margin=0.957 | — |
| 9 | service_scan(honeypot) | 1 | 1.00 | Q margin=1.1017 | — |
| 10 | stop | 0 | 1.00 | Q margin=0.5076 | — |

## ASCII summary

```
Episode: ep_20261209T145509_dqn_s23  strategy=dqn  seed=23  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.20   0.20   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.20   0.20   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(dmz)          +2h   0.60   0.20   0.00     19.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.60   0.20   0.00     33.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(dmz)            —   0.60   0.20   0.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(dmz)            —   0.60   0.20   0.00     -3.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(internal)     +1h   0.80   0.20   1.00      9.0       5 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   8  host_discovery(honeypot)     +1h   1.00   0.20   1.00      9.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   9  service_scan(honeypot)       +1s   1.00   0.40   1.00      2.0       1
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  10  stop                           —   1.00   0.40   1.00      0.0       1
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=3

Finished: 10 steps, critical=1.00, service=0.40, reason=stop
Critical discovered at step 7
```
