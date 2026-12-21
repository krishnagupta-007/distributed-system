# 🌐 Distributed Systems

> Notes, references and implementations covering the core concepts of distributed systems — from consensus and replication to partitioning, CAP and consistency models.

![GitHub last commit](https://img.shields.io/github/last-commit/krishnagupta-007/distributed-system)
![GitHub repo size](https://img.shields.io/github/repo-size/krishnagupta-007/distributed-system)
![License](https://img.shields.io/badge/license-MIT-blue)
![Status](https://img.shields.io/badge/status-learning%20in%20public-brightgreen)

---

## 📖 Table of Contents

- [What is a Distributed System?](#-what-is-a-distributed-system)
- [Why Distributed Systems?](#-why-distributed-systems)
- [Core Concepts](#-core-concepts)
  - [Consensus](#1-consensus)
  - [Replication](#2-replication)
  - [Partitioning (Sharding)](#3-partitioning-sharding)
  - [CAP Theorem](#4-cap-theorem)
  - [Consistency Models](#5-consistency-models)
  - [Failure Models](#6-failure-models)
  - [Time and Clocks](#7-time-and-clocks)
  - [Leader Election](#8-leader-election)
- [Consensus Algorithms at a Glance](#-consensus-algorithms-at-a-glance)
- [Distributed System Patterns](#-distributed-system-patterns)
- [Folder Structure](#-folder-structure)
- [Getting Started](#-getting-started)
- [Learning Roadmap](#-learning-roadmap)
- [Further Reading](#-further-reading)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🧠 What is a Distributed System?

A **distributed system** is a collection of independent computers (nodes) that appear to its users as a single coherent system. The nodes communicate over a network and coordinate their actions to achieve a common goal.

Key characteristics:

- **No shared memory** — nodes communicate only by passing messages.
- **Concurrency** — multiple nodes execute simultaneously, often on the same data.
- **Partial failure** — some components may fail while others keep working.
- **No global clock** — nodes cannot perfectly agree on the current time.
- **Scalability** — capacity grows by adding more nodes.

Examples in the wild: databases (Cassandra, DynamoDB, Spanner), coordination services (etcd, ZooKeeper), message brokers (Kafka), and large-scale web systems (Google, Amazon, Netflix).

---

## 🎯 Why Distributed Systems?

| Goal | How distribution helps |
|------|------------------------|
| **Scalability** | Add nodes horizontally to handle more load |
| **Availability** | Redundancy keeps the system up when nodes fail |
| **Fault tolerance** | Failures are isolated and recovered from |
| **Latency** | Place data and compute close to users |
| **Throughput** | Parallelism across many machines |

---

## 🔑 Core Concepts

### 1. Consensus

Consensus is the problem of getting a group of nodes to **agree on a single value** despite failures. It underpins leader election, replicated state machines and distributed transactions.

- **Properties:** agreement, validity, termination.
- **Algorithms:** Paxos, Raft, Zab, Viewstamped Replication.
- **FLP impossibility:** in a fully asynchronous network with even one crash failure, deterministic consensus cannot be guaranteed to terminate.

### 2. Replication

Replication keeps **multiple copies of data** on different nodes for availability and durability.

| Strategy | Description | Trade-off |
|----------|-------------|-----------|
| **Leader–follower** | One leader accepts writes, followers replicate | Simple, leader is a bottleneck |
| **Multi-leader** | Several leaders accept writes | Conflict resolution needed |
| **Leaderless** | Clients write to quorums (Dynamo-style) | High availability, complex reads/writes |

Quorum formula: a write succeeds when `W` replicas acknowledge, a read when `R` respond, and `W + R > N` guarantees overlap.

### 3. Partitioning (Sharding)

Partitioning splits data across nodes so each node holds a subset.

- **Range partitioning** — contiguous key ranges (good for scans).
- **Hash partitioning** — hash(key) mod N (even distribution).
- **Consistent hashing** — minimal data movement when nodes join/leave.
- **Rebalancing** — moving partitions when the cluster changes.

### 4. CAP Theorem

In the presence of a network **P**artition, a distributed system can guarantee at most one of **C**onsistency or **A**vailability.

```mermaid
flowchart TD
    CAP["CAP Theorem"] --> C["Consistency: all nodes see the same data"]
    CAP --> A["Availability: every request gets a response"]
    CAP --> P["Partition tolerance: survives network splits"]
    CP["CP Systems — etcd, ZooKeeper, HBase"] -.-> C
    CP -.-> P
    AP["AP Systems — Cassandra, DynamoDB, Riak"] -.-> A
    AP -.-> P
    CA["CA Systems — single-node only"] -.-> C
    CA -.-> A
```

> **PACELC** extends CAP: in the absence of partitions (E), you still trade **L**atency against **C**onsistency.

### 5. Consistency Models

From strongest to weakest:

| Model | Guarantee |
|--------|-----------|
| **Linearizability** | Operations appear atomic and in real-time order |
| **Sequential consistency** | All nodes see operations in the same order |
| **Causal consistency** | Causally related operations are seen in order |
| **Read-your-writes** | A client sees its own writes |
| **Monotonic reads** | Once a client reads a value, it never sees an older one |
| **Eventual consistency** | Replicas converge if writes stop |

### 6. Failure Models

- **Crash-stop / crash-recovery** — a node halts and may or may not come back.
- **Omission failures** — messages are lost or dropped.
- **Byzantine failures** — nodes may behave arbitrarily or maliciously.
- **Network partitions** — groups of nodes lose connectivity.

### 7. Time and Clocks

- **Physical clocks** drift; NTP keeps them roughly in sync.
- **Logical clocks** (Lamport timestamps) capture causality without real time.
- **Vector clocks** detect concurrent events.
- **Hybrid Logical Clocks (HLC)** combine both.

### 8. Leader Election

Choosing a single node to coordinate work: Bully algorithm, Ring algorithm, or consensus-based election (Raft, ZooKeeper, etcd leases).

---

## ⚙️ Consensus Algorithms at a Glance

| Algorithm | Used by | Notes |
|-----------|---------|-------|
| **Paxos** | Google Chubby, Spanner | Theoretically foundational, hard to implement |
| **Raft** | etcd, Consul, CockroachDB | Designed for understandability |
| **Zab** | Apache ZooKeeper | Atomic broadcast based |
| **PBFT** | Hyperledger, permissioned chains | Tolerates Byzantine faults |

---

## 🧩 Distributed System Patterns

- **Service discovery** — nodes find each other (Consul, etcd, Kubernetes DNS).
- **Load balancing** — distribute requests across nodes.
- **Circuit breaker** — stop calling a failing dependency.
- **Retry with backoff + idempotency** — safe retries on transient failures.
- **Saga pattern** — distributed transactions via compensating actions.
- **Two-phase commit (2PC)** — atomic commit across participants (blocking).
- **Outbox / event sourcing** — reliable event publishing.
- **Idempotent consumers** — exactly-once effects with at-least-once delivery.

---

## 📁 Folder Structure

```
distributed-system/
├── README.md
├── docs/
│   ├── consensus/
│   ├── replication/
│   ├── partitioning/
│   └── consistency/
├── implementations/
│   ├── raft/
│   ├── gossip/
│   └── consistent-hashing/
├── labs/
└── resources/
```

| Folder | Contents |
|--------|----------|
| `docs/` | Concept notes, diagrams and summaries |
| `implementations/` | Hands-on code for algorithms |
| `labs/` | Small experiments and exercises |
| `resources/` | Papers, talks and reading lists |

---

## 🚀 Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/krishnagupta-007/distributed-system.git
   cd distributed-system
   ```

2. **Explore the docs** — start with `docs/consensus/` and `docs/consistency/`.

3. **Run an implementation** — each folder under `implementations/` has its own README with setup instructions.

4. **Contribute** — pick a topic, add notes or code, and open a pull request.

---

## 🗺️ Learning Roadmap

1. Fundamentals — failures, time, clocks, message passing
2. Replication and consistency models
3. CAP, PACELC and quorums
4. Consensus — Paxos, then Raft
5. Partitioning and rebalancing
6. Distributed transactions and sagas
7. Real-world case studies — Kafka, Cassandra, Spanner

---

## 📚 Further Reading

- *Designing Data-Intensive Applications* — Martin Kleppmann
- *Distributed Systems* — Maarten van Steen & Andrew S. Tanenbaum
- *Distributed Systems: Principles and Paradigms* — Tanenbaum & van Steen
- The Raft paper — *In Search of an Understandable Consensus Algorithm* (Ongaro & Ousterhout)
- The Dynamo paper — *Amazon's Highly Available Key-value Store*
- The Spanner paper — *Google's Globally-Distributed Database*

---

## 🤝 Contributing

Contributions are welcome! Open an issue to discuss ideas, or submit a pull request with notes, diagrams or implementations.

1. Fork the repo
2. Create a branch: `git checkout -b feature/topic-name`
3. Commit your changes: `git commit -m "docs: add notes on ..."`
4. Push and open a pull request

---

## 📄 License

This project is licensed under the MIT License.


---

# MiniKV — Replicated Distributed Key-Value Store

MiniKV is a beginner-friendly distributed systems implementation in this repository. It runs three independent FastAPI nodes, each with its own SQLite database, and replicates writes to configured peers over HTTP.

> **Educational prototype, not production storage.** It does not implement consensus, leader election, automatic replica repair, authentication, TLS, or guaranteed strong consistency.

## Architecture

```text
                  Client
                    |
                Node 1 (API)
                 /       \
          HTTP replicate  HTTP replicate
               /             \
          Node 2             Node 3
          SQLite             SQLite

      Write quorum = local node + peer acknowledgements
```

Each node accepts PUT and GET requests. On a write, the receiving node persists locally, sends the key/value/version to peers concurrently, and counts its own acknowledgement plus successful peer responses. If the count is below `WRITE_QUORUM`, it returns HTTP 503. The local write is not rolled back.

## Features

- Three independent service processes with separate SQLite files.
- PUT and GET key/value API.
- Synchronous HTTP peer replication.
- Configurable write quorum.
- Per-key version numbers.
- Health and cluster configuration endpoints.
- Docker Compose deployment.
- Pytest suite and GitHub Actions CI.

## Run with Docker Compose

Requires Docker Engine and the Docker Compose plugin.

```bash
docker compose up --build
```

| Node | URL |
|---|---|
| Node 1 | http://localhost:8001 |
| Node 2 | http://localhost:8002 |
| Node 3 | http://localhost:8003 |

Health check: `curl http://localhost:8001/health`

Write a value:

```bash
curl -X PUT http://localhost:8001/kv/greeting \
  -H 'Content-Type: application/json' \
  -d '{"value":"hello distributed world"}'
```

Read from another node: `curl http://localhost:8002/kv/greeting`

Inspect node configuration: `curl http://localhost:8001/cluster`

Stop with `docker compose down`. Named volumes preserve data. Use `docker compose down -v` to delete volumes too.

## Run locally without Docker

Use Python 3.11+ (3.12 recommended).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start each command in a separate terminal from the repository root:

```bash
NODE_ID=node1 DATABASE_PATH=data/node1.db PEERS=http://localhost:8002,http://localhost:8003 WRITE_QUORUM=2 uvicorn app.main:app --port 8001

NODE_ID=node2 DATABASE_PATH=data/node2.db PEERS=http://localhost:8001,http://localhost:8003 WRITE_QUORUM=2 uvicorn app.main:app --port 8002

NODE_ID=node3 DATABASE_PATH=data/node3.db PEERS=http://localhost:8001,http://localhost:8002 WRITE_QUORUM=2 uvicorn app.main:app --port 8003
```

## API

- `GET /health`: returns node ID and health status.
- `GET /cluster`: returns node ID, peers, quorum, cluster size, and local key count.
- `PUT /kv/{key}`: accepts JSON `{"value":"hello"}`, stores and replicates. Returns 503 if quorum is not reached; local data may still be stored.
- `GET /kv/{key}`: reads the local replica or returns 404.
- `PUT /internal/replicate/{key}`: internal peer replication endpoint.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `NODE_ID` | node1 | Node identity |
| `DATABASE_PATH` | data/<NODE_ID>.db | SQLite file |
| `PEERS` | empty | Comma-separated peer base URLs |
| `WRITE_QUORUM` | 1 | Required acknowledgements including local node |
| `REQUEST_TIMEOUT` | 2.0 | Peer request timeout in seconds |

For three nodes, quorum 2 means the local node and at least one peer must acknowledge. Quorum 3 requires every node.

## Tests

```bash
pytest -q
```

Tests use temporary SQLite files and do not require Docker.

## Limitations

1. **No consensus or leader election:** concurrent writes on different nodes can diverge.
2. **Local versions only:** counters are not globally unique; concurrent updates can conflict.
3. **No read repair:** GET reads only the node contacted.
4. **No anti-entropy:** offline nodes do not automatically catch up.
5. **Partial writes:** quorum failure does not roll back the local database write.
6. **No security layer:** no authentication, authorization, or TLS.
7. **SQLite is local storage:** it keeps the demo simple, not production scale.

## Suggested experiments

- Stop one peer and test whether quorum 2 remains reachable.
- Stop both peers and observe a quorum failure.
- Set quorum to 3 and compare availability.
- Restart a node and verify its SQLite volume preserves local data.
