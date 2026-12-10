# Topology — `apex_enterprise_v1`

**Apex Enterprise v1** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).


Optimal actions: **10** | Budget: **45**

## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz — 10.60.1.0/24"]
        host01["host01\n10.60.1.10"]
        host02["host02 ⇄\n10.60.1.11"]
        host03["host03\n10.60.1.12"]
        host04["host04\n10.60.1.13"]
        host05["host05\n10.60.1.14"]
        host06["host06\n10.60.1.15"]
    end
    attacker --> dmz
    subgraph vpn ["vpn — 10.60.2.0/24"]
        host07["host07 ⇄\n10.60.2.10"]
        host08["host08\n10.60.2.11"]
        host09["host09\n10.60.2.12"]
        host10["host10\n10.60.2.13"]
    end
    subgraph mgmt ["mgmt — 10.60.3.0/24"]
        host11["host11\n10.60.3.10"]
        host12["host12\n10.60.3.11"]
        host13["host13\n10.60.3.12"]
        host14["host14\n10.60.3.13"]
        host15["host15\n10.60.3.14"]
    end
    subgraph user ["user — 10.60.4.0/24"]
        host16["host16\n10.60.4.10"]
        host17["host17\n10.60.4.11"]
        host18["host18\n10.60.4.12"]
        host19["host19\n10.60.4.13"]
        host20["host20\n10.60.4.14"]
        host21["host21\n10.60.4.15"]
        host22["host22\n10.60.4.16"]
        host23["host23\n10.60.4.17"]
    end
    subgraph server ["server — 10.60.5.0/24"]
        host24["host24 ⇄\n10.60.5.10"]
        host25["host25 ★\n10.60.5.11"]
        host26["host26\n10.60.5.12"]
        host27["host27\n10.60.5.13"]
        host28["host28\n10.60.5.14"]
        host29["host29\n10.60.5.15"]
        host30["host30\n10.60.5.16"]
        host31["host31\n10.60.5.17"]
    end
    subgraph db ["db — 10.60.6.0/24"]
        host32["host32 ★\n10.60.6.10"]
        host33["host33\n10.60.6.11"]
        host34["host34\n10.60.6.12"]
        host35["host35\n10.60.6.13"]
    end
    subgraph backup ["backup — 10.60.7.0/24"]
        host36["host36 ★\n10.60.7.10"]
        host37["host37\n10.60.7.11"]
        host38["host38\n10.60.7.12"]
        host39["host39\n10.60.7.13"]
    end
    subgraph monitoring ["monitoring — 10.60.8.0/24"]
        host40["host40\n10.60.8.10"]
        host41["host41\n10.60.8.11"]
        host42["host42\n10.60.8.12"]
        host43["host43\n10.60.8.13"]
    end
    subgraph dev ["dev — 10.60.9.0/24"]
        host44["host44\n10.60.9.10"]
        host45["host45\n10.60.9.11"]
        host46["host46\n10.60.9.12"]
        host47["host47\n10.60.9.13"]
        host48["host48\n10.60.9.14"]
    end
    host02 -. pivot .-> vpn
    host02 -. pivot .-> mgmt
    host07 -. pivot .-> user
    host07 -. pivot .-> server
    host24 -. pivot .-> db
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef pivot fill:#bbdefb,stroke:#1565c0
    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4
    class host02 pivot
    class host07 pivot
    class host24 pivot
    class host25 critical
    class host32 critical
    class host36 critical
```

## Pivot graph

Which pivot hosts unlock which subnets.

```mermaid
flowchart LR
    host02[host02] -.->|pivot| vpn[vpn]
    host02[host02] -.->|pivot| mgmt[mgmt]
    host07[host07] -.->|pivot| user[user]
    host07[host07] -.->|pivot| server[server]
    host24[host24] -.->|pivot| db[db]
```

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz"]
        host01["host01"]
        host02["host02"]
        host03["host03"]
        host04["host04"]
        host05["host05"]
        host06["host06"]
    end
    subgraph vpn ["vpn"]
        host07["host07"]
        host08["host08"]
        host09["host09"]
        host10["host10"]
    end
    subgraph mgmt ["mgmt"]
        host11["host11"]
        host12["host12"]
        host13["host13"]
        host14["host14"]
        host15["host15"]
    end
    subgraph user ["user"]
        host16["host16"]
        host17["host17"]
        host18["host18"]
        host19["host19"]
        host20["host20"]
        host21["host21"]
        host22["host22"]
        host23["host23"]
    end
    subgraph server ["server"]
        host24["host24"]
        host25["host25 ★"]
        host26["host26"]
        host27["host27"]
        host28["host28"]
        host29["host29"]
        host30["host30"]
        host31["host31"]
    end
    subgraph db ["db"]
        host32["host32 ★"]
        host33["host33"]
        host34["host34"]
        host35["host35"]
    end
    subgraph backup ["backup"]
        host36["host36 ★"]
        host37["host37"]
        host38["host38"]
        host39["host39"]
    end
    subgraph monitoring ["monitoring"]
        host40["host40"]
        host41["host41"]
        host42["host42"]
        host43["host43"]
    end
    subgraph dev ["dev"]
        host44["host44"]
        host45["host45"]
        host46["host46"]
        host47["host47"]
        host48["host48"]
    end
    attacker -->|"1 service_scan(dmz)"| dmz
    host02 -->|"2 pivot(host02)"| vpn
    vpn -->|"3 service_scan(mgmt)"| mgmt
    mgmt -->|"4 service_scan(vpn)"| vpn
    host07 -->|"5 pivot(host07)"| user
    user -->|"6 service_scan(server)"| server
    server -->|"7 service_scan(user)"| user
    host24 -->|"8 pivot(host24)"| db
    db -->|"9 service_scan(db)"| host32
    host32 -->|"10 stop"| stop_node[STOP]
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef oracleEdge stroke:#2e7d32,stroke-width:2px
    class host25 critical
    class host32 critical
    class host36 critical
```

## Oracle step list

| Step | Action | Cost |
| ---- | ------ | ---- |
| 1 | `service_scan(dmz)` | 3 |
| 2 | `pivot(host02)` | 2 |
| 3 | `service_scan(mgmt)` | 3 |
| 4 | `service_scan(vpn)` | 3 |
| 5 | `pivot(host07)` | 2 |
| 6 | `service_scan(server)` | 3 |
| 7 | `service_scan(user)` | 3 |
| 8 | `pivot(host24)` | 2 |
| 9 | `service_scan(db)` | 3 |
| 10 | `stop` | 0 |
