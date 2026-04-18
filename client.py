import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

# ---------------- CLIENT CONFIG ----------------
SERVER_IP = "10.250.191.14"  # Server IP (change to your server)
PORT = 65432

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((SERVER_IP, PORT))
except Exception as e:
    messagebox.showerror("Connection Error", f"Cannot connect to server:\n{e}")
    exit()

# ---------------- GUI SETUP ----------------
win = tk.Tk()
win.title("Client - Send Question")
win.geometry("550x450")

chat_box = scrolledtext.ScrolledText(win, state='disabled', wrap='word', font=("Consolas", 10))
chat_box.pack(padx=10, pady=10, fill='both', expand=True)

msg_entry = tk.Entry(win, font=("Consolas", 11))
msg_entry.pack(padx=10, pady=5, fill='x')

def update_chat(msg):
    chat_box.config(state='normal')
    chat_box.insert('end', msg + "\n")
    chat_box.yview('end')
    chat_box.config(state='disabled')

def receive_messages():
    while True:
        try:
            data = client.recv(1024)
            if not data:
                break
            update_chat(data.decode('utf-8'))
        except:
            update_chat("[SERVER DISCONNECTED]")
            break

def send_question():
    msg = msg_entry.get().strip()
    if msg:
        client.send(msg.encode('utf-8'))
        update_chat(f"You: {msg}")
        msg_entry.delete(0, 'end')

send_btn = tk.Button(win, text="Send Question", bg="#4CAF50", fg="white", command=send_question)
send_btn.pack(pady=5)

threading.Thread(target=receive_messages, daemon=True).start()
win.mainloop()
