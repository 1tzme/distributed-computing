# Raft-Lite Leader Election (Lab 3)

## Description

This project is a simplified implementation of the Raft consensus algorithm focused on **leader election only**.  
The system consists of 3–5 distributed nodes running on AWS EC2 instances. Each node can act as a **Follower**, **Candidate**, or **Leader**.

The implementation demonstrates how nodes elect a leader using randomized election timeouts, exchange votes via HTTP, and maintain leadership using periodic heartbeats. The project also shows how the system reacts to leader failure and performs re-election.

The scope of the project is limited to leader election and does not include log replication or state machine synchronization.

---

## Technologies Used

- **Python 3**
- **HTTP / JSON** for inter-node communication
- **threading** for background processes
- **AWS EC2** for distributed deployment
- **Linux (Ubuntu)** environment

---

## System Architecture

Each node runs an HTTP server and exposes the following endpoints:

- `GET /status` — returns node state and metadata
- `POST /vote` — handles vote requests during elections
- `POST /heartbeat` — handles leader heartbeats

Nodes communicate directly with their peers using HTTP requests. All nodes run identical code and differ only by configuration.

---

## Node Roles

- **Follower**  
  Waits for heartbeats from the leader. If no heartbeat is received within a randomized timeout, the node starts a new election.

- **Candidate**  
  Increments its term, votes for itself, and requests votes from peers. Becomes leader if a majority is reached.

- **Leader**  
  Sends periodic heartbeat messages to all followers to maintain leadership.

---

## Election Logic

1. A follower does not receive a heartbeat within the election timeout.
2. The follower becomes a candidate and increments the term.
3. The candidate votes for itself and requests votes from peers.
4. If a majority of votes is received, the candidate becomes leader.
5. The leader sends periodic heartbeats to followers.
6. If the leader fails, a new election is triggered automatically.

---

## Setup and Installation

### Requirements
- Python 3 installed on all nodes
- 3 AWS EC2 instances with open ports (e.g. 8000–8002)
- Network connectivity between instances

### Installation
```bash
sudo apt update
sudo apt install -y python3
```

Copy the following files to each EC2 instance:

- `raft_node.py`
- `raft_client.py`

---

## Running the Cluster

Example configuration for 3 nodes:

### Node A

```bash
python3 raft_node.py --id A --port 8000 \
--peers http://<IP_B>:8001,http://<IP_C>:8002
```

### Node B

```bash
python3 raft_node.py --id B --port 8001 \
--peers http://<IP_A>:8000,http://<IP_C>:8002
```

### Node C

```bash
python3 raft_node.py --id C --port 8002 \
--peers http://<IP_A>:8000,http://<IP_B>:8001
```

---

## Monitoring the Cluster

To check the status of all nodes:

```bash
python3 raft_client.py \
--nodes http://<IP_A>:8000,http://<IP_B>:8001,http://<IP_C>:8002 \
status-all
```

The output shows the current term, role, and leader of each node.

---

## Demonstrated Scenarios

### Scenario A — Normal Leader Election

* All nodes are started simultaneously.
* One node becomes leader after receiving majority votes.
* Other nodes remain followers and receive heartbeats.

### Scenario B — Leader Failure

* The current leader is stopped manually.
* Remaining nodes detect heartbeat timeout.
* A new election is triggered and a new leader is selected with an incremented term.

---

## Results

* Leader election works correctly using majority voting.
* Heartbeat mechanism prevents unnecessary elections.
* The system successfully recovers from leader failure.
* Term numbers increase correctly after re-election.

---

## Conclusion

This project demonstrates the core principles of the Raft leader election algorithm in a distributed environment.
It shows how fault tolerance and consensus can be achieved using simple mechanisms such as timeouts, voting, and heartbeats.

The implementation was successfully deployed and tested on AWS EC2 with multiple nodes.

## Author

- [![Github Profile](https://img.shields.io/badge/github-1tzme-purple?logo=github)](https://github.com/1tzme)
[![Telegram Profile](https://img.shields.io/badge/telegram-@i1tzme-blue?logo=telegram)](https://t.me/i1tzme)