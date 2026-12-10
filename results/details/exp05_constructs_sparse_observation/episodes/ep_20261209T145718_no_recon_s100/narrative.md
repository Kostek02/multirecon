# Episode narrative: ep_20261209T145718_no_recon_s100

- **Strategy:** no_recon
- **Scenario:** sparse_observation_v1
- **Seed:** 100
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | stop | 0 | 0.00 | — | — |

## ASCII summary

```
Episode: ep_20261209T145718_no_recon_s100  strategy=no_recon  seed=100  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  stop                           —   0.00   0.00   0.00      0.0      16
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None

Finished: 1 steps, critical=0.00, service=0.00, reason=stop
```
