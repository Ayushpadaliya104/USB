import tkinter as tk
from tkinter import messagebox
import winreg
import hashlib

saved_password = hashlib.sha256("033911".encode()).hexdigest()

def disable_usb():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SYSTEM\CurrentControlSet\Services\USBSTOR",
            0,
            winreg.KEY_SET_VALUE
        )

        winreg.SetValueEx(key, "Start", 0, winreg.REG_DWORD, 4)
        winreg.CloseKey(key)

        messagebox.showinfo("Success", "USB Disabled")

    except PermissionError:
        messagebox.showerror("Error", "Run as Administrator")


def enable_usb():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SYSTEM\CurrentControlSet\Services\USBSTOR",
            0,
            winreg.KEY_SET_VALUE
        )

        winreg.SetValueEx(key, "Start", 0, winreg.REG_DWORD, 3)
        winreg.CloseKey(key)

        messagebox.showinfo("Success", "USB Enabled")

    except PermissionError:
        messagebox.showerror("Error", "Run as Administrator")


def check_password(action):
    entered = password_entry.get()
    hashed = hashlib.sha256(entered.encode()).hexdigest()

    if hashed == saved_password:

        if action == "disable":
            disable_usb()

        elif action == "enable":
            enable_usb()

    else:
        messagebox.showerror("Error", "Wrong Password")


root = tk.Tk()
root.title("USB Locker")
root.geometry("400x250")

title = tk.Label(root, text="USB Security Locker", font=("Arial", 18, "bold"))
title.pack(pady=20)

password_label = tk.Label(root, text="Enter Password")
password_label.pack()

password_entry = tk.Entry(root, show="*", width=30)
password_entry.pack(pady=10)

disable_btn = tk.Button(
    root,
    text="Disable USB",
    bg="red",
    fg="white",
    width=20,
    height=2,
    command=lambda: check_password("disable")
)
disable_btn.pack(pady=10)

enable_btn = tk.Button(
    root,
    text="Enable USB",
    bg="green",
    fg="white",
    width=20,
    height=2,
    command=lambda: check_password("enable")
)
enable_btn.pack(pady=10)

root.mainloop()