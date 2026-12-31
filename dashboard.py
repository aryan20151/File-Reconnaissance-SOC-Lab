
import tkinter as tk
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "logs", "system_info.json")

root = tk.Tk()
root.title("SOC Reconnaissance Dashboard")
root.geometry("650x500")
root.configure(bg="#101820")

title = tk.Label(
    root,
    text="SOC SYSTEM MONITORING",
    font=("Arial", 20, "bold"),
    bg="#101820",
    fg="#00C8FF"
)
title.pack(pady=25)

def load_data():
    if not os.path.exists(JSON_FILE):
        return None

    with open(JSON_FILE, "r") as file:
        return json.load(file)

data = load_data()

if data:
    fields = [
        ("Username", data.get("username", "N/A")),
        ("Hostname", data.get("hostname", "N/A")),
        ("Operating System", data.get("operating_system", "N/A")),
        ("OS Version", data.get("os_version", "N/A")),
        ("Architecture", data.get("architecture", "N/A")),
        ("Timestamp", data.get("timestamp", "N/A"))
    ]

    for name, value in fields:
        frame = tk.Frame(root, bg="#1B2836")
        frame.pack(fill="x", padx=35, pady=6)

        tk.Label(
            frame,
            text=name,
            font=("Arial", 11, "bold"),
            bg="#1B2836",
            fg="#00C8FF",
            width=18,
            anchor="w"
        ).pack(side="left", padx=10, pady=12)

        tk.Label(
            frame,
            text=str(value),
            font=("Arial", 11),
            bg="#1B2836",
            fg="white"
        ).pack(side="left", padx=10)

else:
    tk.Label(
        root,
        text="No system information found.",
        bg="#101820",
        fg="white"
    ).pack(pady=40)

tk.Label(
    root,
    text="LOCAL SOC LAB | Authorized Simulation",
    font=("Arial", 9),
    bg="#101820",
    fg="#8A9BAA"
).pack(side="bottom", pady=15)

root.mainloop()
