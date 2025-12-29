# Lab1. RPC Implementation and Deployment on AWS EC2

## Description
This project implements a simple Remote Procedure Call (RPC) system as part of the Distributed Computing course (Lab 1).

The system consists of:
- RPC Server — executes remote functions
- RPC Client — sends requests, handles timeouts and retries

The client and server are deployed on separate AWS EC2 instances and communicate over TCP sockets using JSON messages.

---

## Technologies
- Python 3
- TCP sockets
- JSON serialization
- AWS EC2 (Ubuntu 22.04)

---

## EC2 Setup and SSH Connection

### 1. Create EC2 Instances
Create two EC2 instances in AWS:
- `rpc-server-node`
- `rpc-client-node`

Requirements:
- OS: Ubuntu 22.04
- Instance type: t2.micro
- Open inbound ports in Security Group:
  - SSH (22)
  - TCP 5000

---

### 2. Connect to EC2 via SSH

From local terminal, connect to each instance:

```bash
ssh -i key.pem ubuntu@SERVER_PUBLIC_IP
```

```bash
ssh -i key.pem ubuntu@CLIENT_PUBLIC_IP
```

Replace `key.pem` with your key file and `SERVER_PUBLIC_IP` / `CLIENT_PUBLIC_IP` with the actual public IP addresses.

### 3. Install Python on EC2
On both **server** and **client** instances, run:

```bash
sudo apt update
sudo apt install python3 python3-pip -y
```

Verify installation:

```bash
python3 --version
```

## RPC Functionality
Implemented remote method:
- `add(a, b)` — returns the sum of two numbers

Each RPC request includes:
- Unique request ID
- Method name
- Parameters

Request example:

``` py
{
    "request_id": str(uuid.uuid4()),
    "method": "add",
    "params": {
        "a": 10,
        "b": 20
    }
}
```

The client supports timeout and retry logic, demonstrating **at-least-once RPC semantics**.

---

## How to Run

### 1. Run the server (on server EC2)
```bash
python3 server.py
```

### 2. Run the client (on client EC2)
```bash
python3 client.py
```

Make sure port **5000** is open in the EC2 security group.

---

## Failure Handling Demonstration

The server introduces an artificial delay before responding:

```py
time.sleep(5)
```

The client has a timeout of 2 seconds and retries the request up to 3 times. This demonstrates how the RPC system behaves under network delays and failures.

## Author

- [![Github Profile](https://img.shields.io/badge/github-1tzme-purple?logo=github)](https://github.com/1tzme)
[![Telegram Profile](https://img.shields.io/badge/telegram-@i1tzme-blue?logo=telegram)](https://t.me/i1tzme)