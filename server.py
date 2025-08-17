import socket

IP = "127.0.0.1"
PORT = 5000
file_path = "notes.md"

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((IP, PORT))
server_socket.listen(1)

print(f"Server is listening on port {IP} in a port {PORT}")
conn, addr = server_socket.accept()
print(f"connected by address{addr}")

with open(file_path,'rb') as file :
    
    print(f"sending the file {file_path}")
    while chunk := file.read(1024) :
        conn.send(chunk)
    print(f"File sent successfully")

#conn.sendall(b"hello from server!")
#conn.close()

#server_socket.close()