
import socket
import threading

HOST = '127.0.0.1'
PORT = 6000

clients = {}

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()

print("Chat Server Started...")
print("Waiting for clients...\n")


def broadcast(message, sender=None):
    for client in list(clients.keys()):
        if client != sender:
            try:
                client.send(message.encode())
            except:
                remove_client(client)


def remove_client(client):
    if client in clients:
        name = clients[client]
        del clients[client]

        client.close()

        print(name, "left the chat.")

        broadcast(name + " left the chat.")


def handle_client(client):
    try:
        name = client.recv(1024).decode().strip()

        if not name:
            client.close()
            return

        clients[client] = name

        print(name, "joined the chat.")

        broadcast(name + " joined the chat.", client)

        while True:
            message = client.recv(1024).decode()

            if not message:
                break

            if message.lower() == "exit":
                break

            full_message = name + ": " + message

            print(full_message)

            broadcast(full_message, client)

    except:
        pass

    finally:
        remove_client(client)


while True:
    client, address = server.accept()

    print("New connection:", address)

    thread = threading.Thread(
        target=handle_client,
        args=(client,),
        daemon=True
    )

    thread.start()
