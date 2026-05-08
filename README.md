## Description

The server listens for incoming TCP connections and exchanges messages with a connected client in a continuous loop. Communication ends when the client sends the message `exit`.

---

## Implementation

The project uses Python's `socket` library:

- `AF_INET` for IPv4 addressing
- `SOCK_STREAM` for TCP protocol
- `bind`, `listen`, `accept` for server setup
- `connect`, `send`, `recv` for client communication

---

## Behavior

1. Server starts and waits for a connection
2. Client connects to server
3. Messages are exchanged in a loop
4. If client sends `exit`, connection is closed

