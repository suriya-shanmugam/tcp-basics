# Common TCP Methods and Usage Patterns

## Common TCP Methods for Data Transfer

### 1. `socket.socket()`
- **Purpose**: Creates a new socket object.
- **Usage**: You specify the **address family** (`AF_INET` for IPv4, `AF_INET6` for IPv6) and **socket type** (`SOCK_STREAM` for TCP).
  
```python
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

2. connect()

Purpose: Used by the client to initiate a connection to a server.

Usage: Connects the socket to a specific address (IP and port).

sock.connect(('localhost', 5000))  # Connect to server on port 5000

3. bind()

Purpose: Used by the server to bind the socket to a specific address and port.

Usage: Makes the socket listen on the specified IP and port.

server_socket.bind(('localhost', 5000))  # Bind server to localhost and port 5000

4. listen()

Purpose: Used by the server to start listening for incoming connections.

Usage: Prepares the server to accept a connection request from clients.

server_socket.listen(1)  # Listen for up to 1 connection

5. accept()

Purpose: Used by the server to accept an incoming client connection. It returns a new socket object for the connection.

Usage: Accepts the incoming connection and establishes communication.

client_socket, client_address = server_socket.accept()

6. send()

Purpose: Used by both client and server to send data over the socket.

Usage: Sends a byte string to the other party.

sock.send(b"Hello, World!")  # Send bytes to the other party

7. recv()

Purpose: Used by both client and server to receive data from the socket.

Usage: Receives data up to the specified buffer size.

data = sock.recv(1024)  # Receive up to 1024 bytes of data

8. close()

Purpose: Used to close the socket after communication is complete.

Usage: Once done with the connection, the socket is closed to free resources.

sock.close()

9. shutdown()

Purpose: Used to disable further sending/receiving on the socket.

Usage: Typically used to shut down both send and receive operations.

sock.shutdown(socket.SHUT_RDWR)  # Disable both send and receive

Common Usage Patterns for TCP Data Transfer
1. Simple Request-Response (Client-Server)

In this pattern, the client sends a request to the server and waits for a response.

Client sends data → Server receives data → Server responds → Client receives response

Example:

Server:

import socket

def handle_client(client_socket):
    data = client_socket.recv(1024)
    print(f"Received: {data.decode()}")
    client_socket.send(b"Hello from the server!")
    client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 5000))
    server_socket.listen(1)
    print("Server is listening...")

    while True:
        client_socket, client_address = server_socket.accept()
        handle_client(client_socket)

start_server()


Client:

import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 5000))
    client_socket.send(b"Hello, Server!")
    data = client_socket.recv(1024)
    print(f"Received from server: {data.decode()}")
    client_socket.close()

start_client()

2. Streaming Data (Large File Transfer)

This pattern breaks the data into chunks for more efficient transmission, often used for large file transfers.

Client sends file in chunks → Server receives chunks and saves to file → Both close connection

Example:

Server (Receiving file):

import socket

def receive_file():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 5000))
    server_socket.listen(1)
    print("Server is listening for file...")

    client_socket, client_address = server_socket.accept()
    with open("received_file.txt", "wb") as f:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            f.write(data)

    print("File received successfully!")
    client_socket.close()
    server_socket.close()

receive_file()


Client (Sending file):

import socket

def send_file(file_path):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 5000))

    with open(file_path, 'rb') as f:
        while chunk := f.read(1024):
            client_socket.send(chunk)

    print("File sent successfully!")
    client_socket.close()

send_file("file_to_send.txt")

3. Bidirectional Communication (Full-Duplex)

Both client and server exchange messages continuously using threads or non-blocking sockets.

Client sends data → Server receives data → Server sends response → Client receives response

Example:

Server:

import socket
import threading

def handle_client(client_socket):
    while True:
        data = client_socket.recv(1024)
        if not data:
            break
        print(f"Received from client: {data.decode()}")
        client_socket.send(b"Message received!")

    client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 5000))
    server_socket.listen(1)
    print("Server is listening...")

    while True:
        client_socket, client_address = server_socket.accept()
        threading.Thread(target=handle_client, args=(client_socket,)).start()

start_server()


Client:

import socket

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 5000))

    while True:
        message = input("Enter message: ")
        client_socket.send(message.encode())
        response = client_socket.recv(1024)
        print(f"Received from server: {response.decode()}")

start_client()

4. Message Framing and Protocols

This pattern is used for structured messages where each message is preceded by a header indicating its length.

Client sends header + data → Server reads header and then receives the data

Example (Message Framing):
import socket
import struct

def send_message(sock, message):
    length = len(message)
    sock.send(struct.pack("I", length))  # Send the length of the message (4 bytes)
    sock.send(message.encode())  # Send the actual message

def receive_message(sock):
    length_data = sock.recv(4)
    length = struct.unpack("I", length_data)[0]
    message = sock.recv(length).decode()
    return message

# Server
def handle_client(client_socket):
    message = receive_message(client_socket)
    print(f"Received message: {message}")
    client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 5000))
    server_socket.listen(1)
    print("Server is listening...")

    while True:
        client_socket, client_address = server_socket.accept()
        handle_client(client_socket)

# Client
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 5000))

    send_message(client_socket, "Hello, Server!")

    client_socket.close()

# To run the server and client:
# start_server()
# start_client()

Conclusion

These are the most common TCP methods and usage patterns for efficient data transfer in client-server communication. You can combine them in various ways to suit the specific requirements of your application, whether it's a simple request-response, large file transfer, or full-duplex communication.