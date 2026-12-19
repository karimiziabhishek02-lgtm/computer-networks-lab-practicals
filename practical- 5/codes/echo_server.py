# echo_server.py
# TCP Echo Server - sends back whatever message the client sends

import socket

HOST = "127.0.0.1"   # localhost (own computer)
PORT = 5050          # port number on which the server listens

# 1. Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow the port to be reused immediately after the server stops
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 2. Bind the socket to the IP address and port
server_socket.bind((HOST, PORT))

# 3. Listen for incoming connections (maximum 5 waiting)
server_socket.listen(5)
print(f"[SERVER] Echo Server started on {HOST}:{PORT}")
print("[SERVER] Waiting for a client to connect...")

# 4. Accept a client connection
client_socket, client_address = server_socket.accept()
print(f"[SERVER] Connected with client {client_address}")

# 5. Receive data and echo it back
while True:
    data = client_socket.recv(1024)          # receive up to 1024 bytes
    if not data:                             # empty data = client closed
        break

    message = data.decode()                  # bytes -> string
    print(f"[SERVER] Received : {message}")

    if message.lower() == "exit":            # client wants to stop
        print("[SERVER] Client sent 'exit'. Closing connection.")
        break

    client_socket.sendall(data)              # send the same data back (echo)
    print(f"[SERVER] Echoed   : {message}")

# 6. Close the sockets
client_socket.close()
server_socket.close()
print("[SERVER] Server stopped.")