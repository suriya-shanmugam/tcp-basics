import socket

IP = "127.0.0.1"
PORT = 5000
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((IP, PORT))


while True :

    data = client_socket.recv(1024)
    print(data.decode())
    if not data :
        break
    

#data = client_socket.recv(1024)
#print(f'received :', data.decode())

client_socket.close()