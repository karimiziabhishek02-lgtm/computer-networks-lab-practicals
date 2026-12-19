
import socket
import threading

HOST = '127.0.0.1'
PORT = 6000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

name = input("Enter your name: ")

client.send(name.encode())

print("\nConnected to Chat Server!")
print("Type 'exit' to leave the chat.\n")


def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                print("\nServer disconnected.")
                break

            print("\n" + message)

        except:
            break

    client.close()


thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

thread.start()


while True:
    try:
        message = input()

        if message.lower() == "exit":
            client.send(message.encode())
            break

        client.send(message.encode())

    except:
        break

client.close()
print("Disconnected from chat.")
