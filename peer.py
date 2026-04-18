import tkinter as tk
from tkinter import scrolledtext, messagebox

# Simulated shared network for P2P chat
class P2PNetwork:
    def __init__(self):
        self.peers = {}  # ip -> ChatWindow instance

    def broadcast(self, sender_ip, msg):
        for ip, peer in self.peers.items():
            if ip != sender_ip:
                peer.display(f"{sender_ip}: {msg}")

network = P2PNetwork()


# =======================================
# Chat Window (One per Peer)
# =======================================
class ChatWindow:
    def __init__(self, parent, my_ip, peer_ips):
        self.my_ip = my_ip
        self.peer_ips = peer_ips

        # Create new independent window
        self.window = tk.Toplevel(parent)
        self.window.title(f"Peer Chat - {my_ip}")
        self.window.geometry("600x500")

        # Register this peer
        network.peers[my_ip] = self

        # --- Chat Box ---
        self.chat_display = scrolledtext.ScrolledText(self.window, width=70, height=20, state='disabled', wrap='word')
        self.chat_display.pack(padx=10, pady=10)

        # --- Connected Peers Label ---
        peer_label = tk.Label(self.window, text=f"Connected Peers: {', '.join(peer_ips)}", fg="blue")
        peer_label.pack()

        # --- Message Entry & Buttons ---
        frame = tk.Frame(self.window)
        frame.pack(pady=5, fill=tk.X, padx=10)

        self.msg_entry = tk.Entry(frame)
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.msg_entry.bind('<Return>', lambda e: self.send_message())

        tk.Button(frame, text="Send", width=10, command=self.send_message).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Reply", width=10, command=self.reply_message, bg="lightblue").pack(side=tk.LEFT, padx=5)

        self.display(f"[CONNECTED] Peer {my_ip} active")

    def send_message(self):
        msg = self.msg_entry.get().strip()
        if not msg:
            return
        self.display(f"You: {msg}")
        network.broadcast(self.my_ip, msg)
        self.msg_entry.delete(0, tk.END)

    def reply_message(self):
        msg = self.msg_entry.get().strip()
        if not msg:
            messagebox.showwarning("Warning", "Please enter a reply message!")
            return
        reply_msg = f"You (reply): {msg}"
        self.display(reply_msg)
        network.broadcast(self.my_ip, f"(reply): {msg}")
        self.msg_entry.delete(0, tk.END)

    def display(self, msg):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, msg + '\n')
        self.chat_display.config(state='disabled')
        self.chat_display.yview(tk.END)


# =======================================
# Setup Window (Main)
# =======================================
class SetupWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("P2P Chat Setup")
        self.root.geometry("420x220")

        tk.Label(root, text="Your IP:").pack(pady=(10, 2))
        self.my_ip = tk.Entry(root, width=30)
        self.my_ip.insert(0, "192.168.43.46")
        self.my_ip.pack()

        tk.Label(root, text="Other Peer IPs (comma separated):").pack(pady=(12, 2))
        self.peer_ips = tk.Entry(root, width=50)
        self.peer_ips.insert(0, "192.168.43.47,192.168.43.48")
        self.peer_ips.pack()

        tk.Button(root, text="Start Chat", width=20, command=self.start_chat).pack(pady=20)

    def start_chat(self):
        my_ip = self.my_ip.get().strip()
        peer_list = [ip.strip() for ip in self.peer_ips.get().split(",") if ip.strip()]
        if not my_ip:
            messagebox.showerror("Error", "Please enter your IP")
            return
        if not peer_list:
            messagebox.showerror("Error", "Please enter at least one peer IP")
            return

        # Open windows for all peers including yourself
        all_peers = [my_ip] + peer_list
        for ip in all_peers:
            ChatWindow(self.root, ip, [p for p in all_peers if p != ip])


# =======================================
# Run App
# =======================================
if __name__ == "__main__":
    root = tk.Tk()
    SetupWindow(root)
    root.mainloop()
