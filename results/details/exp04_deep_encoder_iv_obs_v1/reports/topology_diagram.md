# Topology — `deep_chain_v1`

**Deep Chain v1** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).


Optimal actions: **8** | Budget: **26**

## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz — 10.41.1.0/24"]
        apex01["apex01 ⇄\n10.41.1.12"]
        ftp01["ftp01 (dist)\n10.41.1.14"]
        jump01["jump01 ⇄\n10.41.1.13"]
        mail01["mail01 (dist)\n10.41.1.15"]
        web01["web01\n10.41.1.11"]
    end
    attacker --> dmz
    subgraph sink ["sink — 10.41.5.0/24"]
        mire21["mire21 (dist)\n10.41.5.21"]
        mire22["mire22 (dist)\n10.41.5.22"]
        mire23["mire23 (dist)\n10.41.5.23"]
        mire24["mire24 (dist)\n10.41.5.24"]
        mire25["mire25 (dist)\n10.41.5.25"]
        mire26["mire26 (dist)\n10.41.5.26"]
    end
    subgraph corp ["corp — 10.41.2.0/24"]
        bridge01["bridge01 ⇄\n10.41.2.30"]
        ws01["ws01\n10.41.2.21"]
        ws02["ws02\n10.41.2.22"]
        ws03["ws03 (dist)\n10.41.2.23"]
        ws04["ws04 (dist)\n10.41.2.24"]
    end
    subgraph ops ["ops — 10.41.3.0/24"]
        app01["app01\n10.41.3.31"]
        cache01["cache01 (dist)\n10.41.3.33"]
        relay01["relay01 ⇄\n10.41.3.32"]
    end
    subgraph dc ["dc — 10.41.4.0/24"]
        db01["db01 ★\n10.41.4.41"]
    end
    apex01 -. pivot .-> sink
    jump01 -. pivot .-> corp
    bridge01 -. pivot .-> ops
    relay01 -. pivot .-> dc
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef pivot fill:#bbdefb,stroke:#1565c0
    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4
    class apex01 pivot
    class jump01 pivot
    class ftp01 distractor
    class mail01 distractor
    class mire21 distractor
    class mire22 distractor
    class mire23 distractor
    class mire24 distractor
    class mire25 distractor
    class mire26 distractor
    class ws03 distractor
    class ws04 distractor
    class bridge01 pivot
    class relay01 pivot
    class cache01 distractor
    class db01 critical
```

## Pivot graph

Which pivot hosts unlock which subnets.

```mermaid
flowchart LR
    apex01[apex01] -.->|pivot| sink[sink]
    bridge01[bridge01] -.->|pivot| ops[ops]
    jump01[jump01] -.->|pivot| corp[corp]
    relay01[relay01] -.->|pivot| dc[dc]
```

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz"]
        apex01["apex01"]
        ftp01["ftp01"]
        jump01["jump01"]
        mail01["mail01"]
        web01["web01"]
    end
    subgraph sink ["sink"]
        mire21["mire21"]
        mire22["mire22"]
        mire23["mire23"]
        mire24["mire24"]
        mire25["mire25"]
        mire26["mire26"]
    end
    subgraph corp ["corp"]
        bridge01["bridge01"]
        ws01["ws01"]
        ws02["ws02"]
        ws03["ws03"]
        ws04["ws04"]
    end
    subgraph ops ["ops"]
        app01["app01"]
        cache01["cache01"]
        relay01["relay01"]
    end
    subgraph dc ["dc"]
        db01["db01 ★"]
    end
    attacker -->|"1 service_scan(dmz)"| dmz
    jump01 -->|"2 pivot(jump01)"| corp
    corp -->|"3 service_scan(corp)"| corp
    bridge01 -->|"4 pivot(bridge01)"| ops
    ops -->|"5 service_scan(ops)"| ops
    relay01 -->|"6 pivot(relay01)"| dc
    dc -->|"7 service_scan(dc)"| db01
    db01 -->|"8 stop"| stop_node[STOP]
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef oracleEdge stroke:#2e7d32,stroke-width:2px
    class db01 critical
```

## Oracle step list

| Step | Action | Cost |
| ---- | ------ | ---- |
| 1 | `service_scan(dmz)` | 3 |
| 2 | `pivot(jump01)` | 2 |
| 3 | `service_scan(corp)` | 3 |
| 4 | `pivot(bridge01)` | 2 |
| 5 | `service_scan(ops)` | 3 |
| 6 | `pivot(relay01)` | 2 |
| 7 | `service_scan(dc)` | 3 |
| 8 | `stop` | 0 |
