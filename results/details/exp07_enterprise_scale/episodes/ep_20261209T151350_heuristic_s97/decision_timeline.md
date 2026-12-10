# Decision timeline — ep_20261209T151350_heuristic_s97

Strategy: **heuristic** | Scenario: **apex_enterprise_v1** | Seed: 97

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
- **Reward:** 39.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 5
- **Action:** `service_scan` mgmt
- **Reward:** 27.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 6
- **Action:** `service_scan` mgmt
- **Reward:** 2.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 7
- **Action:** `host_discovery` vpn
- **Reward:** 29.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 8
- **Action:** `pivot` host07
- **Reward:** 68.0
- **Critical coverage:** 0.25
- **Rationale:** R2

## Step 9
- **Action:** `service_scan` vpn
- **Reward:** 27.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 10
- **Action:** `host_discovery` server
- **Reward:** 69.0
- **Critical coverage:** 0.5
- **Rationale:** R4

## Step 11
- **Action:** `service_scan` server
- **Reward:** 37.0
- **Critical coverage:** 0.5
- **Rationale:** R3

## Step 12
- **Action:** `pivot` host24
- **Reward:** 33.0
- **Critical coverage:** 0.5
- **Rationale:** R2

## Step 13
- **Action:** `service_scan` server
- **Reward:** 7.0
- **Critical coverage:** 0.5
- **Rationale:** R3

## Step 14
- **Action:** `host_discovery` db
- **Reward:** 39.0
- **Critical coverage:** 0.75
- **Rationale:** R4

## Step 15
- **Action:** `service_scan` db
- **Reward:** 22.0
- **Critical coverage:** 0.75
- **Rationale:** R3

## Step 16
- **Action:** `stop` 
- **Reward:** 0.0
- **Critical coverage:** 0.75
- **Rationale:** R1
