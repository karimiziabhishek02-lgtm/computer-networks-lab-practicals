# echo_client.py
# TCP Echo Client - sends messages to the server and prints the echoed reply

import socket

SERVER_IP = "127.0.0.1"   # server address (same computer)
SERVER_PORT = 5050        # port number on which the server listens

# 1. Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connect to the server
client_socket.connect((SERVER_IP, SERVER_PORT))
print(f"[CLIENT] Connected to server {SERVER_IP}:{SERVER_PORT}")
print("[CLIENT] Type a message (type 'exit' to quit)")

# 3. Send messages and receive the echo
while True:
    message = input("Enter message: ")
    client_socket.sendall(message.encode())      # string -> bytes, then send

    if message.lower() == "exit":                # stop the client
        print("[CLIENT] Closing connection.")
        break

    reply = client_socket.recv(1024).decode()    # receive the echoed message
    print(f"[CLIENT] Echo from server: {reply}")

# 4. Close the socket
client_socket.close()