import socket
import threading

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

def client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', 5000))

    # Start threads for sending and receiving data
    threading.Thread(target=receive_data, args=(sock,)).start()
    threading.Thread(target=send_data, args=(sock,)).start()

def server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 5000))
    server_socket.listen(1)
    
    client_socket, client_address = server_socket.accept()
    print(f"Connection established with {client_address}")

    # Start threads for sending and receiving data
    threading.Thread(target=receive_data, args=(client_socket,)).start()
    threading.Thread(target=send_data, args=(client_socket,)).start()

if __name__ == "__main__":
    # Run server in one process
    # server()

    # Run client in another process
    client()
