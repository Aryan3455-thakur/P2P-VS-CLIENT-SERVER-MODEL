import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

# ---------------- SERVER CONFIG ----------------
HOST = "10.250.191.14"  # your computer IP
PORT = 65432

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

clients = {}  # {conn: addr}

# ---------------- GUI SETUP ----------------
win = tk.Tk()
win.title("Server - Auto Reply System")
win.geometry("550x450")

chat_box = scrolledtext.ScrolledText(win, state='disabled', wrap='word', font=("Consolas", 10))
chat_box.pack(padx=10, pady=10, fill='both', expand=True)

def update_chat(msg):
    chat_box.config(state='normal')
    chat_box.insert('end', msg + "\n")
    chat_box.yview('end')
    chat_box.config(state='disabled')

def handle_client(conn, addr):
    update_chat(f"[CONNECTED] Client {addr}")
    clients[conn] = addr
    conn.send(f"[SERVER] Connected successfully from {HOST}:{PORT}".encode('utf-8'))

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            msg = data.decode('utf-8')
            update_chat(f"Client {addr}: {msg}")

            # --- AUTO REPLY LOGIC ---
            reply = f"Work on '{msg}' is done ✅"
            conn.send(f"[SERVER REPLY] {reply}".encode('utf-8'))
            update_chat(f"Replied to {addr}: {reply}")

        except Exception as e:
            update_chat(f"[ERROR] {addr}: {e}")
            break

    conn.close()
    update_chat(f"[DISCONNECTED] {addr}")
    del clients[conn]

def start_server():
    update_chat(f"[SERVER STARTED] Listening on {HOST}:{PORT}")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

threading.Thread(target=start_server, daemon=True).start()

win.mainloop()
