import socket
from layout import create_gui

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("Waiting for client...")

conn, addr = server.accept()

root, listbox, receive_btn, send_btn, entry = create_gui("Server")

def receive():
    try:
        message = conn.recv(1024).decode()
        listbox.insert("end", "Client: " + message)
    except:
        pass

def send():
    message = entry.get()

    if message != "":
        conn.send(message.encode())
        listbox.insert("end", "Server: " + message)
        entry.delete(0, "end")

receive_btn.config(command=receive)
send_btn.config(command=send)

root.mainloop()
