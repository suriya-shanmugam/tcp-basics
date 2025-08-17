import socket
import threading
import time

# Function to handle receiving data
def receive_data(sock):
    while True:
        data = sock.recv(1024)
        if data:
            print(f"Received: {data.decode()}")
        else:
            break

# Function to handle sending data
def send_data(sock):
    while True:
        message = input("Enter message: ")
        sock.send(message.encode())

# Function to set up listening for incoming connection
def listen_for_connections(port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', port))  # Listen on a specific port
    server_socket.listen(1)  # Only allow one connection at a time

    print(f"Listening on port {port}...")
    client_socket, client_address = server_socket.accept()
    print(f"Connection established with {client_address}")

    # Start threads for sending and receiving data
    threading.Thread(target=receive_data, args=(client_socket,)).start()
    threading.Thread(target=send_data, args=(client_socket,)).start()

# Function to connect to another process (peer) with retry logic
def connect_to_peer(port, retries=5, delay=2):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    attempt = 0
    while attempt < retries:
        try:
            client_socket.connect(('localhost', port))  # Try to connect
            print(f"Connected to peer on port {port}")
            break  # Successfully connected, exit loop
        except ConnectionRefusedError:
            print(f"Connection failed, retrying in {delay} seconds...")
            attempt += 1
            time.sleep(delay)  # Wait before retrying
    
    if attempt == retries:
        print(f"Failed to connect after {retries} attempts.")
        client_socket.close()
        return None

    # Start threads for sending and receiving data once connected
    threading.Thread(target=receive_data, args=(client_socket,)).start()
    threading.Thread(target=send_data, args=(client_socket,)).start()

    return client_socket

# Main function to simulate peer-to-peer communication
def start_peer(port_to_listen, port_to_connect):
    # Start listening on one port
    threading.Thread(target=listen_for_connections, args=(port_to_listen,)).start()

    # Connect to another peer
    connect_to_peer(port_to_connect)

# Start the peer process with a listening port and a connecting port
if __name__ == "__main__":
    start_peer(5000, 5001)  # Peer 1 listens on port 5000 and connects to 5001
    #start_peer(5001, 5002)  # Peer 1 listens on port 5000 and connects to 5001
