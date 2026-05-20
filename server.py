import socket
import threading
from datetime import datetime

HOST = '0.0.0.0'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []


def save_log(message):
    with open("chat_logs.txt", "a") as file:
        time = datetime.now().strftime("%H:%M:%S")
        file.write(f"[{time}] {message}\n")


def broadcast(message):
    for client in clients:
        client.send(message.encode())


def handle(client):
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                break

            print(message)
            save_log(message)
            broadcast(message)

        except:
            index = clients.index(client)
            nickname = nicknames[index]

            clients.remove(client)
            nicknames.remove(nickname)

            leave_msg = f"{nickname} left the chat!"
            print(leave_msg)

            save_log(leave_msg)
            broadcast(leave_msg)

            client.close()
            break


def receive():
    print("Server is running...\n")

    while True:
        client, address = server.accept()

        print(f"Connected with {str(address)}")

        client.send("NICK".encode())
        nickname = client.recv(1024).decode()

        nicknames.append(nickname)
        clients.append(client)

        join_msg = f"{nickname} joined the chat!"
        print(join_msg)

        save_log(join_msg)
        broadcast(join_msg)

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()


receive()