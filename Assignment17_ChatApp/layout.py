from tkinter import *

def create_gui(title):
    root = Tk()
    root.title(title)
    root.geometry("300x350")

    listbox = Listbox(root, width=40, height=15)
    listbox.pack(pady=5)

    receive_btn = Button(root, text="Receive")
    receive_btn.pack()

    send_btn = Button(root, text="Send")
    send_btn.pack()

    entry = Entry(root, width=40)
    entry.pack(fill=X, padx=5, pady=5)

    entry.focus_set()

    return root, listbox, receive_btn, send_btn, entry