## P2P Pattern
Pattern where two independent processes each listen and connect independently is definitely possible and is commonly used in scenarios where both processes need to communicate bidirectionally without relying on one to be the server or the other to be the client. This pattern can be implemented using peer-to-peer (P2P) communication or dual-client-server architecture.

In this case, both processes:

Listen on separate ports (or even the same port with multiplexing).

Connect to each other independently.

Can send and receive messages simultaneously, without a strict client-server hierarchy.

## Pattern Overview

In a P2P-like model, both processes act as both server and client at the same time. This means that:

Each process listens for incoming connections.

Each process also connects to the other process.

Both processes can send and receive data concurrently, allowing for full-duplex communication.

## Example Use Cases

File sharing: Both processes are responsible for initiating the transfer and receiving data.

Chat applications: Both processes can send and receive messages independently.

Distributed systems: Systems where multiple nodes exchange data without a strict client-server relationship.

### How to Implement in Python

1. Listening Independently and Connecting Independently

Each process can:

Listen for incoming connections on its own socket.

Connect to the other process at the same time.

This can be achieved with threading or asynchronous IO to handle sending and receiving in parallel.

