# Computer Networks Lab

This repository has the source code and notes for my Computer Networks practical sessions. Session 1 covers network hardware and troubleshooting tools. Sessions 2 to 5 are socket programming labs in Python, using DNS-style lookups, UDP and TCP.

All programs use Python 3 and built-in libraries only (`socket`, `threading`, `time`, `os`, `hashlib`, `re`), so nothing needs to be installed. I wrote and tested them on Windows 11 using VS Code.

## Table of Contents

- [Overview of Practical Sessions](#overview-of-practical-sessions)
- [Repository Structure](#repository-structure)
- [Prerequisites and Setup](#prerequisites-and-setup)
- [How to Run](#how-to-run)
- [Running Between Two Laptops](#running-between-two-laptops)
- [Troubleshooting](#troubleshooting)
- [Author](#author)

## Overview of Practical Sessions

| Session | Topic | Protocol | Default port | Files |
| --- | --- | --- | --- | --- |
| 1 | Network hardware and connectivity troubleshooting | None | None | `hardware_identification.md`, `troubleshooting_report.md` |
| 2 | DNS-based client-server application | UDP | 5300 | `server.py`, `client.py` |
| 3 | Connectionless client-server messaging | UDP | 6000 | `server.py`, `client.py` |
| 4 | Reliable text and file transfer | TCP | 5000 | `server.py`, `client.py` |
| 5 | Echo client and server, and a chat application | TCP | 7000 (echo), 7001 (chat) | `echo_server.py`, `echo_client.py`, `chat_server.py`, `chat_client.py` |

### Session 1: Network Hardware and Connectivity Troubleshooting

**Objective:** Identify standard network hardware and diagnose connectivity problems in a small office or home network.

**Covered:**

- Hardware: network interface cards (NICs), Layer 2 switches, routers, access points, and Ethernet cables (Cat5e/Cat6, straight-through and crossover).
- Diagnostic commands: `ipconfig` / `ifconfig`, `ping`, `tracert` / `traceroute`, `nslookup` / `dig`, `netstat` and `arp`.

**Deliverables:** A hardware identification summary and step-by-step troubleshooting logs for IP misconfiguration, gateway errors and physical link failures.

### Session 2: DNS-Based Client-Server Application

**Objective:** Build a client-server application where the client sends a domain name, the server resolves it to an IP address, and the result is sent back over sockets.

**How it works:**

- The client sends a domain name (for example `google.com`) to the server over UDP.
- The server checks the format with a regular expression, then looks in its local cache.
- If the name is not cached, the server resolves it with `socket.gethostbyname()`, saves the result for 60 seconds and replies.
- Invalid or non-existent domains get a clear error message, and the client shows a timeout message if the server does not reply.
- Each request runs in its own thread, so several clients can be served at the same time.

**Run:** `python server.py` in one terminal, then `python client.py` in another. Type a domain name at the prompt and `exit` to quit.

### Session 3: Connectionless UDP Client-Server Application

**Objective:** Build a connectionless messaging application using UDP sockets, similar to the chat and ping features of an online game.

**How it works:**

- Clients send `sendto()` datagrams to the server, which passes chat messages on to every other player. There is no connection and no delivery guarantee.
- Each client runs a receiver thread, so messages from other players appear while you are typing.
- Commands: `/ping` (round-trip time), `/players` (who is online) and `/quit`.
- Ctrl+C exits cleanly, and the Windows `ConnectionResetError` is handled in both programs.

**Run:** `python server.py` in one terminal, then `python client.py` in two more terminals using different player names.

### Session 4: Reliable TCP File and Text Transfer

**Objective:** Transfer text messages and files reliably between two systems using TCP, as in an internal file-sharing tool.

**How it works:**

- TCP is a stream of bytes, so every message starts with a one-line header that says what follows and how many bytes there are.
- Every file is sent with a SHA-256 checksum, and the receiver discards the file if the checksums do not match.
- An uploaded file is saved as `name.part` first and renamed only after the check passes, so a cut transfer never leaves a half file.
- The server keeps files in `shared_files/`, and clients save downloads in `downloads/`. Both folders are created automatically.
- One thread per client lets several people connect at once.

**Client commands:**

| Command | What it does |
| --- | --- |
| `list` | Shows the files on the server |
| `upload <filename>` | Sends a file to the server |
| `download <filename>` | Gets a file from the server |
| `text <message>` | Sends a text message to the server |
| `messages` | Reads the text messages stored on the server |
| `quit` | Disconnects |

**Run:** `python server.py` in one terminal, then `python client.py` in another.

### Session 5: Echo Client and Server, and a Chat Application

**Objective:** Implement an echo client and server, and a multi-user chat application, using TCP at the transport layer.

**Echo (`echo_server.py`, `echo_client.py`):**

- The server sends back exactly the bytes it receives. It handles each client in its own thread.
- The client keeps reading until the whole echo has arrived, because TCP is a stream and one `recv()` may return only part of it.
- Type `quit` to exit.

**Chat (`chat_server.py`, `chat_client.py`):**

- Each user enters a name and joins. The server passes every message to all the other users and prints it on its own console.
- The server announces when someone joins or leaves, rejects a name that is already in use, and tells everyone when it shuts down.
- A lock protects the shared list of users, because several threads use it at once.
- Commands: `/users` (who is online) and `/quit`.

**Run the echo programs:**

```
python echo_server.py
python echo_client.py
```

**Run the chat programs** (server in one terminal, then a client in each of two or more other terminals):

```
python chat_server.py
python chat_client.py
```

**Sample output, echo client:**

```
Connected to echo server 127.0.0.1:7000
Type a message and press Enter. Type quit to exit.
You: hello server
Echo from server: hello server
You: TCP echo test 123
Echo from server: TCP echo test 123
You: quit
Client closed.
```

**Sample output, chat client (Abhishek):**

```
Enter your name: Abhishek
* Welcome Abhishek! Type /users to see who is online and /quit to leave.
* Rohan joined the chat
Abhishek> Hi Rohan, are you there?
[10:42:31] Rohan: Yes! Ready to start
Abhishek> Great, lets go
* Rohan left the chat
```

## Repository Structure

```
Computer-Networks-Lab/
├── Session-01-Hardware-Troubleshooting/
│   ├── hardware_identification.md
│   └── troubleshooting_report.md
├── Session-02-DNS-Client-Server/
│   ├── server.py
│   └── client.py
├── Session-03-UDP-Messaging/
│   ├── server.py
│   └── client.py
├── Session-04-TCP-File-Transfer/
│   ├── server.py
│   └── client.py
├── Session-05-Echo-and-Chat/
│   ├── echo_server.py
│   ├── echo_client.py
│   ├── chat_server.py
│   └── chat_client.py
└── README.md
```

## Prerequisites and Setup

- **Operating system:** Windows 11 (the programs only use the standard library, so they should also run on Linux and macOS).
- **Python:** Python 3.8 or newer.
- **Terminal:** Command Prompt, PowerShell or the VS Code terminal. Session 1 diagnostics need an administrator terminal for some commands.

Clone the repository:

```
git clone https://github.com/your-username/Computer-Networks-Lab.git
cd Computer-Networks-Lab
```

## How to Run

For Sessions 2 to 5, open separate terminals for the server and for each client. **Always start the server first.**

1. Open a terminal in the session folder and start the server:

   ```
   cd Session-04-TCP-File-Transfer
   python server.py
   ```

2. Open a second terminal in the same folder and start a client:

   ```
   cd Session-04-TCP-File-Transfer
   python client.py
   ```

3. To stop a program, type the quit command shown in its prompt, or press **Ctrl+C**.

By default, the clients connect to `127.0.0.1` (the same laptop). The server address is the line near the top of each client file (`SERVER` or `SERVER_IP`).

**Windows notes:**

- A blocking `accept()` or `recvfrom()` does not react to Ctrl+C on Windows, so the servers use a 1-second socket timeout and catch `KeyboardInterrupt`.
- Windows raises `ConnectionResetError` (WinError 10054) when the other side closes suddenly. The programs catch it and carry on instead of crashing.

## Running Between Two Laptops

Sessions 2 to 5 can run with the server on one laptop and the client on another.

1. Connect both laptops to the same Wi-Fi network or phone hotspot.
2. On the server laptop, run `ipconfig` and note the **IPv4 Address** under the Wi-Fi adapter.
3. On the server laptop, make sure the server listens on every network: the `HOST` line in the server file must be exactly `HOST = '0.0.0.0'`. The Session 2 and Session 3 servers use `127.0.0.1` by default, so change them.
4. On the client laptop, put the server laptop's IP address in the server address line of the client file, for example `SERVER_IP = '192.168.1.5'`. Save the file.
5. On the server laptop, allow the port through Windows Firewall. Open PowerShell **as Administrator** and run one of these, using the port from the table above:

   ```
   netsh advfirewall firewall add rule name="Lab TCP" dir=in action=allow protocol=TCP localport=5000
   netsh advfirewall firewall add rule name="Lab UDP" dir=in action=allow protocol=UDP localport=6000
   ```

6. Start the server, then check the connection from the client laptop (TCP sessions only):

   ```
   Test-NetConnection 192.168.1.5 -Port 5000
   ```

   `TcpTestSucceeded : True` means the port is reachable.
7. Start the client.

## Troubleshooting

| Problem | Likely cause and fix |
| --- | --- |
| `Could not connect ... Is the server running?` | The server is not running, the IP address is wrong, or the firewall is blocking the port. Check each one. |
| The error message shows two spaces before the IP | There is a stray space inside the quotes of the IP address. It often comes from copying the address from `ipconfig`. Remove the space. |
| `Could not start the server` with `Address already in use` | An old copy of the server is still running. Close it, or find it with `Get-NetTCPConnection -LocalPort 5000 -State Listen` and stop it with `Stop-Process -Id <number> -Force`. |
| It worked before but not today | Your IP address changed after reconnecting to Wi-Fi. Run `ipconfig` again and update the client file. |
| It connects on one laptop but not from the other | Check the firewall rule from the section above, any antivirus firewall (such as McAfee) and that `HOST` is `0.0.0.0`. |
| Both laptops are on the same Wi-Fi but still cannot connect | Some college or office networks stop devices from reaching each other. Use a phone hotspot instead. |

## Author

Abhishek, B.Tech Computer Science (2nd year)
