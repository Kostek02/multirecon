# Episode narrative: ep_20261209T150228_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=51.9443 | — |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=8.4384 | — |
| 3 | stop | 0 | 0.00 | Q margin=0.3 | — |

## ASCII summary

```
Episode: ep_20261209T150228_q_learning_s68  strategy=q_learning  seed=68  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.12   0.12   0.00     27.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.25   0.12   0.00     19.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=10.2384 margin=8.4384
      scan_duration_ms=0
   3  stop                           —   0.25   0.12   0.00      0.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None
      q_learning: Q=0.0 margin=0.3

Finished: 3 steps, critical=0.00, service=0.12, reason=stop
```
