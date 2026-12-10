# Episode narrative: ep_20261209T145517_dqn_s100

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 100
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=1.941 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=4.4796 | — |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=0.1786 | — |
| 5 | host_discovery(honeypot) | 0 | 1.00 | Q margin=0.9182 | redundant |
| 6 | host_discovery(honeypot) | 1 | 1.00 | Q margin=1.1121 | — |
| 7 | service_scan(honeypot) | 1 | 1.00 | Q margin=0.2676 | — |
| 8 | service_scan(internal) | 0 | 1.00 | Q margin=0.2219 | redundant |

## ASCII summary

```
Episode: ep_20261209T145517_dqn_s100  strategy=dqn  seed=100  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     57.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.60   0.60   0.00     33.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  host_discovery(internal)     +1h   0.80   0.60   1.00     24.0       8 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  host_discovery(honeypot)       —   0.80   0.60   1.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(honeypot)     +1h   1.00   0.60   1.00      9.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  service_scan(honeypot)       +1s   1.00   0.80   1.00      2.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  service_scan(internal)         —   1.00   0.80   1.00     -5.0       0
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 4
```
