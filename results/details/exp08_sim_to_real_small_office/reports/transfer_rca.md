# Transfer RCA — exp08_sim_to_real_small_office

## Summary comparison

| Strategy | Backend | Critical | Steps | Service cov | Redundancy | Success |
| -------- | ------- | -------- | ----- | ----------- | ---------- | ------- |
| dqn | offline_fixture | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| heuristic | offline_fixture | 1.0 | 9.0 | 1.0 | 0.0 | 1.0 |
| q_learning | offline_fixture | 1.0 | 7.0 | 1.0 | 0.0 | 1.0 |
| dqn | live | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| heuristic | live | 1.0 | 9.0 | 1.0 | 0.0 | 1.0 |
| q_learning | live | 1.0 | 7.0 | 1.0 | 0.0 | 1.0 |

## Classification

- **Heuristic:** partial transfer — critical asset found live but path degraded (9.0 steps vs 7.0 offline Q-L baseline).
- **Contributing factors:** `phantom_host_filtering`, sparse live scan ranges, heuristic R1 catalogue stopping under incomplete service coverage.

## Episode diagnostics

## Q-table state space

- States in checkpoint: 3138
- Mean actions per state: 1.5

## Q-Learning live episode

- Unseen state steps: 1
- Unique state keys: 7
- Phantom hosts filtered: 0
- Redundant actions: 0
- First oracle divergence: None

## Scoped sim-to-real claim (protocol v1.0.1)

- Heuristic may claim **critical discovery** maintenance live (with efficiency caveat).
- Q-L may **not** claim transfer; report as negative evidence for fixture-trained tabular policies.
- Do not retrain checkpoint to reverse outcome without protocol amendment.
