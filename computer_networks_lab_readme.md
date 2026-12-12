# Computer Networks Practical Lab Repository

This repository contains the source code, documentation, and troubleshooting reports for the Computer Networks practical sessions. The labs cover foundational networking hardware, diagnostic utilities, and socket programming using DNS, UDP, and TCP protocols.

---

## 📋 Table of Contents
- [Overview of Practical Sessions](#-overview-of-practical-sessions)
  - [Session 1: Network Hardware & Connectivity Troubleshooting](#session-1-network-hardware--connectivity-troubleshooting)
  - [Session 2: DNS-Based Client-Server Application](#session-2-dns-based-client-server-application)
  - [Session 3: Connectionless UDP Client-Server Application](#session-3-connectionless-udp-client-server-application)
  - [Session 4: Reliable TCP File & Text Transfer Application](#session-4-reliable-tcp-file--text-transfer-application)
- [Repository Structure](#-repository-structure)
- [Prerequisites & Setup](#-prerequisites--setup)
- [How to Run](#-how-to-run)

---

## 🧪 Overview of Practical Sessions

### Session 1: Network Hardware & Connectivity Troubleshooting
* **Objective:** Identify standard network hardware components and diagnose connectivity issues within a simulated or physical Small Office/Home Office (SOHO) network.
* **Key Components Covered:**
  * **Hardware:** Network Interface Cards (NICs), Layer 2 Switches, Routers, Access Points, and Ethernet Cables (Cat5e/Cat6, Straight-through vs. Crossover).
  * **Diagnostic Commands:** `ipconfig` / `ifconfig`, `ping`, `tracert` / `traceroute`, `nslookup` / `dig`, `netstat`, and `arp`.
* **Deliverables:** Hardware identification summary and step-by-step troubleshooting logs resolving IP misconfigurations, gateway errors, and physical link failures.

### Session 2: DNS-Based Client-Server Application
* **Objective:** Develop a client-server application using socket communication that accepts domain name queries from a client, resolves them to their corresponding IP addresses, and returns the results.
* **Key Concepts:**
  * Domain Name System (DNS) resolution workflow.
  * Socket binding, listening, and hostname-to-IP mapping (e.g., via local lookup tables or system DNS resolvers like `gethostbyname()` / `getaddrinfo()`).
* **Use Case:** Simulating a custom local DNS resolver service.

### Session 3: Connectionless UDP Client-Server Application
* **Objective:** Build a connectionless client-server messaging system using User Datagram Protocol (UDP) sockets.
* **Key Concepts:**
  * Datagram transmission (`sendto()` and `recvfrom()`).
  * Low-latency, connectionless communication without handshake overhead or guaranteed delivery.
* **Use Case:** Simulating real-time communication systems, telemetry streams, or multiplayer online gaming state updates.

### Session 4: Reliable TCP File & Text Transfer Application
* **Objective:** Implement a connection-oriented client-server application using Transmission Control Protocol (TCP) sockets to transfer text messages and files reliably between two systems.
* **Key Concepts:**
  * Three-way handshake (`connect()`, `listen()`, `accept()`).
  * Stream-oriented data transfer (`send()` and `recv()`), packet sequencing, error checking, and buffer chunking for file integrity.
* **Use Case:** Simulating internal organizational file-sharing tools.

---

## 📁 Repository Structure

```text
Computer-Networks-Lab/
├── Session-01-Hardware-Troubleshooting/
│   ├── hardware_identification.md
│   └── troubleshooting_report.md
├── Session-02-DNS-Client-Server/
│   ├── dns_server.py        # (or .c / .java)
│   └── dns_client.py
├── Session-03-UDP-Messaging/
│   ├── udp_server.py
│   └── udp_client.py
├── Session-04-TCP-File-Transfer/
│   ├── tcp_server.py
│   ├── tcp_client.py
│   └── sample_file.txt
└── README.md
```

---

## ⚙️ Prerequisites & Setup

* **Operating System:** Windows, Linux, or macOS
* **Runtime / Compiler:** Python 3.8+ (or GCC / JDK depending on your implementation language)
* **Network Tools:** Standard OS terminal/command prompt with administrative privileges (for Session 1 diagnostics)

Clone the repository to your local machine:
```bash
git clone https://github.com/your-username/Computer-Networks-Lab.git
cd Computer-Networks-Lab
```

---

## 🚀 How to Run

For socket programming labs (**Sessions 2, 3, and 4**), open two separate terminal windows (one for the server and one for the client):

1. **Start the Server first:**
   ```bash
   cd Session-02-DNS-Client-Server
   python dns_server.py
   ```

2. **Run the Client in a second terminal:**
   ```bash
   cd Session-02-DNS-Client-Server
   python dns_client.py
   ```

*(Note: Ensure the server IP address and port number configured in the client script match the active server instance, using `127.0.0.1` for local loopback testing.)*