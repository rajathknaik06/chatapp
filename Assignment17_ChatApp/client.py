import socket
from layout import create_gui

client = socket.socket()
client.connect(("localhost", 9999))

root, listbox, receive_btn, send_btn, entry = create_gui("Client")

def receive():
    try:
        message = client.recv(1024).decode()
        listbox.insert("end", "Server: " + message)
    except:
        pass

def send():
    message = entry.get()

    if message != "":
        client.send(message.encode())
        listbox.insert("end", "Client: " + message)
        entry.delete(0, "end")

receive_btn.config(command=receive)
send_btn.config(command=send)

root.mainloop()