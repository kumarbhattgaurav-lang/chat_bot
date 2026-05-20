import socket
import threading
import tkinter as tk
from tkinter import simpledialog
from tkinter.scrolledtext import ScrolledText

HOST = '127.0.0.1'   # Change to server IP for LAN
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

root = tk.Tk()
root.title("LAN Chat App")
root.geometry("500x500")

nickname = simpledialog.askstring("Nickname", "Enter your nickname")

chat_area = ScrolledText(root)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

msg_entry = tk.Entry(root, font=("Arial", 14))
msg_entry.pack(padx=10, pady=10, fill=tk.X)

muted = False


def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "NICK":
                client.send(nickname.encode())
            else:
                chat_area.insert(tk.END, message + "\n")
                chat_area.yview(tk.END)

        except:
            print("An error occurred!")
            client.close()
            break


def send_message(event=None):
    global muted

    message = msg_entry.get()

    if message == "/exit":
        client.close()
        root.quit()

    elif message == "/mute":
        muted = not muted

        status = "Muted" if muted else "Unmuted"
        chat_area.insert(tk.END, f"System: {status}\n")

    else:
        if not muted:
            full_message = f"{nickname}: {message}"
            client.send(full_message.encode())

    msg_entry.delete(0, tk.END)


msg_entry.bind("<Return>", send_message)

receive_thread = threading.Thread(target=receive)
receive_thread.start()

root.mainloop()