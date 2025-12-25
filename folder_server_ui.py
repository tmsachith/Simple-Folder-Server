import os
import subprocess
import tkinter as tk
from tkinter import filedialog, scrolledtext
import socket
import threading

PORT = 7272

# ----------- GET REAL IPV4 USING SOCKET TRICK -----------
def get_wifi_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"


# ----------- UI SETUP -----------
app = tk.Tk()
app.title("Simple Folder Server")
app.geometry("600x400")

log_box = scrolledtext.ScrolledText(app, width=70, height=20, font=("Consolas", 10))
log_box.pack(pady=10)

server_process = None

def log(text):
    log_box.insert(tk.END, text + "\n")
    log_box.see(tk.END)


# ----------- SERVER START LOGIC IN BACKGROUND THREAD -----------
def start_server(folder):
    global server_process

    os.chdir(folder)

    server_process = subprocess.Popen(
        ["python", "-m", "http.server", str(PORT), "--bind", "0.0.0.0"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        universal_newlines=True
    )

    for line in server_process.stdout:
        log(line.strip())


def select_folder():
    folder = filedialog.askdirectory()
    if not folder:
        log("No folder selected.")
        return

    ip = get_wifi_ip()
    url = f"http://{ip}:{PORT}"
    log(f"Selected folder: {folder}")
    log(f"Server URL: {url}")
    log("-" * 50)

    thread = threading.Thread(target=start_server, args=(folder,), daemon=True)
    thread.start()
    log("Server started. You can access it now.\n")


# ----------- BUTTON (MISSING BEFORE) -----------
button = tk.Button(app, text="Select Folder & Start Server", command=select_folder, font=("Arial", 12))
button.pack(pady=5)


# ----------- TKINTER MAIN LOOP (MISSING BEFORE) -----------
app.mainloop()
