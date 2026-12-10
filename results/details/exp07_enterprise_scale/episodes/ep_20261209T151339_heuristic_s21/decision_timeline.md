# Decision timeline — ep_20261209T151339_heuristic_s21

Strategy: **heuristic** | Scenario: **apex_enterprise_v1** | Seed: 21

## Step 1
- **Action:** `host_discovery` dmz
- **Reward:** 59.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 2
- **Action:** `pivot` host02
- **Reward:** 68.0
- **Critical coverage:** 0.0
- **Rationale:** R2

## Step 3
- **Action:** `service_scan` dmz
- **Reward:** 27.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 4
- **Action:** `host_discovery` mgmt
- **Reward:** 29.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 5
- **Action:** `service_scan` mgmt
- **Reward:** 27.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 6
- **Action:** `host_discovery` vpn
- **Reward:** 39.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 7
- **Action:** `pivot` host07
- **Reward:** 68.0
- **Critical coverage:** 0.25
- **Rationale:** R2

## Step 8
- **Action:** `service_scan` vpn
- **Reward:** 12.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 9
- **Action:** `service_scan` vpn
- **Reward:** 2.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 10
- **Action:** `host_discovery` server
- **Reward:** 59.0
- **Critical coverage:** 0.5
- **Rationale:** R4

## Step 11
- **Action:** `pivot` host24
- **Reward:** 33.0
- **Critical coverage:** 0.5
- **Rationale:** R2

## Step 12
- **Action:** `service_scan` server
- **Reward:** 42.0
- **Critical coverage:** 0.5
- **Rationale:** R3

## Step 13
- **Action:** `host_discovery` db
- **Reward:** 39.0
- **Critical coverage:** 0.75
- **Rationale:** R4

## Step 14
- **Action:** `service_scan` db
- **Reward:** 32.0
- **Critical coverage:** 0.75
- **Rationale:** R3

## Step 15
- **Action:** `stop` 
- **Reward:** 0.0
- **Critical coverage:** 0.75
- **Rationale:** R1
