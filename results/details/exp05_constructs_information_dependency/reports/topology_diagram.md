# Topology — `information_dependency_v2`

**Information Dependency v2** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).


Optimal actions: **6** | Budget: **30**

## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz — 10.30.1.0/24"]
        dns01["dns01 (dist)\n10.30.1.14"]
        jump01["jump01\n10.30.1.12"]
        printer01["printer01 (dist)\n10.30.1.13"]
        web01["web01\n10.30.1.11"]
    end
    attacker --> dmz
    subgraph corp ["corp — 10.30.2.0/24"]
        app01["app01\n10.30.2.21"]
        bridge01["bridge01 (dist)\n10.30.2.22"]
        files01["files01 (dist)\n10.30.2.23"]
        ldap01["ldap01 (dist)\n10.30.2.24"]
    end
    subgraph ops ["ops — 10.30.3.0/24"]
        bastion01["bastion01 ⇄\n10.30.3.31"]
        build01["build01 (dist)\n10.30.3.34"]
        ci01["ci01 (dist)\n10.30.3.32"]
        mon01["mon01 (dist)\n10.30.3.33"]
    end
    subgraph secure ["secure — 10.30.4.0/24"]
        backup01["backup01 (dist)\n10.30.4.42"]
        db01["db01 ★\n10.30.4.41"]
        replica01["replica01 (dist)\n10.30.4.44"]
        vault01["vault01 (dist)\n10.30.4.43"]
    end
    bastion01 -. pivot .-> secure
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef pivot fill:#bbdefb,stroke:#1565c0
    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4
    class printer01 distractor
    class dns01 distractor
    class bridge01 distractor
    class files01 distractor
    class ldap01 distractor
    class bastion01 pivot
    class ci01 distractor
    class mon01 distractor
    class build01 distractor
    class db01 critical
    class backup01 distractor
    class vault01 distractor
    class replica01 distractor
```

## Pivot graph

Which pivot hosts unlock which subnets.

```mermaid
flowchart LR
    bastion01[bastion01] -.->|pivot| secure[secure]
```

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz"]
        dns01["dns01"]
        jump01["jump01"]
        printer01["printer01"]
        web01["web01"]
    end
    subgraph corp ["corp"]
        app01["app01"]
        bridge01["bridge01"]
        files01["files01"]
        ldap01["ldap01"]
    end
    subgraph ops ["ops"]
        bastion01["bastion01"]
        build01["build01"]
        ci01["ci01"]
        mon01["mon01"]
    end
    subgraph secure ["secure"]
        backup01["backup01"]
        db01["db01 ★"]
        replica01["replica01"]
        vault01["vault01"]
    end
    attacker -->|"1 service_scan(dmz)"| dmz
    dmz -->|"2 service_scan(corp)"| corp
    corp -->|"3 service_scan(ops)"| ops
    bastion01 -->|"4 pivot(bastion01)"| secure
    secure -->|"5 service_scan(secure)"| db01
    db01 -->|"6 stop"| stop_node[STOP]
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef oracleEdge stroke:#2e7d32,stroke-width:2px
    class db01 critical
```

## Oracle step list

| Step | Action | Cost |
| ---- | ------ | ---- |
| 1 | `service_scan(dmz)` | 3 |
| 2 | `service_scan(corp)` | 3 |
| 3 | `service_scan(ops)` | 3 |
| 4 | `pivot(bastion01)` | 2 |
| 5 | `service_scan(secure)` | 3 |
| 6 | `stop` | 0 |
