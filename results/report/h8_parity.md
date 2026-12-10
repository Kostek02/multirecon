# H8 — Offline simulation vs live Docker parity

Tolerance: critical coverage Δ ≤ 0.15 (preregistered evaluation protocol).  
Same topology; live = docker-compose + Nmap fixtures. Not cross-topology transfer.

## Status

| Leg | Campaign | Status |
| --- | --- | --- |
| Offline sim tiny | `exp08_sim_baseline_tiny_office` | `complete` |
| Live Docker tiny | `exp08_sim_to_real_tiny_office` | `complete` |
| Offline sim small | `exp08_sim_baseline_small_office` | `complete` |
| Live Docker small | `exp08_sim_to_real_small_office` | `complete` |

## Tiny office — critical coverage & steps

| Strategy | Offline crit (n=100) | Live crit (n=30) | Δ crit | Offline steps | Live steps |
| --- | ---: | ---: | ---: | ---: | ---: |
| dqn | 1.000 | 1.000 | 0.000 | 5.7 | 9.0 |
| heuristic | 1.000 | 1.000 | 0.000 | 5.7 | 6.0 |
| q_learning | 0.980 | 1.000 | 0.020 | 7.1 | 46.0 |

Live Docker tiny **H8 coverage verdict: pass** (max Δ=0.020). Cost/step blow-up for `q_learning` is a behaviour note, not a coverage fail.

## Small office — critical coverage & steps

| Strategy | Offline crit (n=100) | Live crit (n=30) | Δ crit | Offline steps | Live steps |
| --- | ---: | ---: | ---: | ---: | ---: |
| dqn | 1.000 | 1.000 | 0.000 | 7.6 | 6.0 |
| heuristic | 0.980 | 1.000 | 0.020 | 11.0 | 9.0 |
| q_learning | 0.790 | 1.000 | 0.210* | 18.6 | 7.0 |

Live Docker small **coverage:** all arms crit=1.0 on live. DQN/heuristic Δcrit ≤ 0.02 (pass).  
\*Q offline mean 0.79 → live 1.0 looks like a **positive** transfer on sufficiency, but |Δ|=0.21 exceeds the 0.15 tolerance if read as strict paired parity — treat as **partial** for Q, pass for DQN/heuristic. Live steps are **stable** (no tiny-style Q blow-up).

### Offline small descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.9600 | 2.4318 | 7.6 | 1.3 | 1.0000 |
| heuristic | 100 | 0.9800 [0.9500, 1.0000] | 0.9875 | 0.9850 | 1.7190 | 11.0 | 2.4 | 0.9600 |
| q_learning | 100 | 0.7900 [0.7100, 0.8700] | 0.9587 | 0.8125 | 1.5238 | 18.6 | 8.1 | 0.5000 |

### Live small descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 3.0000 | 6.0 | 1.0 | 1.0000 |
| heuristic | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 2.0000 | 9.0 | 2.0 | 1.0000 |
| q_learning | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 2.5714 | 7.0 | 2.0 | 1.0000 |

## Offline tiny descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 1.6036 | 5.7 | 2.1 | 1.0000 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9825 | 0.9825 | 1.5925 | 5.7 | 1.0 | 1.0000 |
| q_learning | 100 | 0.9800 [0.9500, 1.0000] | 0.9850 | 0.9675 | 1.7956 | 7.1 | 2.7 | 0.9800 |

## Live tiny descriptive

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.7500 | 0.8889 | 9.0 | 6.0 | 0.0000 |
| heuristic | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 1.5000 | 6.0 | 2.0 | 1.0000 |
| q_learning | 30 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.7500 | 0.1739 | 46.0 | 43.0 | 0.0000 |
