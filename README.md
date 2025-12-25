# Simple Folder Server (Windows)

This tool lets you share a folder on your computer over your local Wi-Fi network.
Anyone connected to the same Wi-Fi can access and download files using a link.

> Works on Windows 10 & 11 — no Python required when using the `.exe`.

---

## 📦 What this app does

- Select a folder on your computer
- Start a local web server for that folder
- Show your local Wi-Fi IP address and access link
- Log every access (device IP + file requested + time)
- Keep the window responsive while running

---

## 🖥 How to run (normal users)

1. Download the latest **`folder_server_ui.exe`**
2. Double-click to open the program
3. Click **“Select Folder & Start Server”**
4. Choose the folder you want to share
5. The app will show a link like:

```
http://192.168.1.103:7272
```

6. Share that link with others connected to **the same Wi-Fi**
7. Users can open the link in a browser to access files

---

## 📌 Notes

- Your shared folder is **read-only**  
  (others can download but cannot upload or delete files)
- Only devices on **your local Wi-Fi network** can connect
- Closing the application **stops the server**

---

## 🔐 Safety Tips

- Do **not** share private folders
- Only use on **trusted Wi-Fi networks**
- When finished sharing, **close the program**
- Do **not** port-forward this to the internet

---

## 📝 Logs

All access is shown inside the app window, including:

```
[2025-01-21 15:13:44] 192.168.1.105 - "GET /file.png HTTP/1.1" 200 -
[2025-01-21 15:14:10] 192.168.1.102 - "GET / HTTP/1.1" 200 -
```

This helps you see who accessed what and when.

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| Other device can't connect | Make sure both are on the **same Wi-Fi** |
| Link shows `127.0.0.1` | Connect to Wi-Fi before running |
| UI freezes or cmd window opens | Use the latest `.exe` version |
| Firewall alert pops up | Click **Allow access** so others can connect |

---

## 📧 Contact

For issues, questions, or suggestions, open an **Issue** on GitHub.
