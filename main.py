import os
import subprocess
import tkinter as tk
from tkinter import messagebox

APP_NAME = "GPT CLIENT.ultra"

def open_minecraft_launcher():
    # Opens the official Minecraft Launcher if installed in a common location.
    candidates = [
        os.path.expandvars(r"%ProgramFiles(x86)%\Minecraft Launcher\MinecraftLauncher.exe"),
        os.path.expandvars(r"%ProgramFiles%\Minecraft Launcher\MinecraftLauncher.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\Minecraft Launcher\MinecraftLauncher.exe"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            subprocess.Popen([path])
            return
    # Microsoft Store installation or custom path
    try:
        os.startfile("minecraft:")
    except Exception:
        messagebox.showinfo(
            "Minecraft Launcher",
            "Не удалось найти лаунчер автоматически.\nОткрой Minecraft Launcher вручную."
        )

def open_minecraft_folder():
    path = os.path.expandvars(r"%APPDATA%\.minecraft")
    os.makedirs(path, exist_ok=True)
    os.startfile(path)

def show_profile(version, edition):
    messagebox.showinfo(
        "Профиль выбран",
        f"Выбран профиль Minecraft {version} — {edition}.\n\n"
        "Запусти эту версию в официальном Minecraft Launcher.\n"
        "Этот лаунчер не устанавливает читы и не обходит античит."
    )

def make_button(parent, text, command, width=24):
    return tk.Button(
        parent, text=text, command=command, width=width,
        bg="#073b78", fg="white", activebackground="#1262b5",
        activeforeground="white", relief="flat", bd=0,
        font=("Segoe UI", 10, "bold"), cursor="hand2",
        padx=10, pady=9
    )

root = tk.Tk()
root.title(APP_NAME)
root.geometry("620x470")
root.minsize(580, 440)
root.configure(bg="#061a38")

header = tk.Frame(root, bg="#082b59", height=78)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(header, text="GPT CLIENT.ultra", bg="#082b59", fg="#eaf6ff",
         font=("Segoe UI", 20, "bold")).pack(pady=(13, 0))
tk.Label(header, text="BLUE HUD  •  WINDOWS 10", bg="#082b59", fg="#55c9ff",
         font=("Segoe UI", 9, "bold")).pack()

body = tk.Frame(root, bg="#061a38")
body.pack(fill="both", expand=True, padx=24, pady=18)

tk.Label(body, text="ВЫБОР ПРОФИЛЯ", bg="#061a38", fg="#8bdcff",
         font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))

row = tk.Frame(body, bg="#061a38")
row.pack(fill="x")
make_button(row, "Minecraft 1.21.11", lambda: show_profile("1.21.11", "Fabric / vanilla")).pack(side="left", padx=(0, 10))
make_button(row, "Minecraft 1.16.5", lambda: show_profile("1.16.5", "Fabric / vanilla")).pack(side="left")

make_button(body, "1.16.5 ULTRA", lambda: show_profile("1.16.5", "ULTRA")).pack(anchor="w", pady=10)

tk.Frame(body, bg="#124477", height=1).pack(fill="x", pady=12)

tk.Label(body, text="БЫСТРЫЕ ДЕЙСТВИЯ", bg="#061a38", fg="#8bdcff",
         font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))
make_button(body, "Открыть Minecraft Launcher", open_minecraft_launcher, 30).pack(anchor="w", pady=4)
make_button(body, "Открыть папку .minecraft", open_minecraft_folder, 30).pack(anchor="w", pady=4)

tk.Label(
    body,
    text="Интерфейс в синей гамме по твоему примеру.\n"
         "Это безопасная оболочка: без читов и обхода античита.",
    bg="#061a38", fg="#a8c9e8", justify="left",
    font=("Segoe UI", 9)
).pack(anchor="w", pady=(18, 0))

footer = tk.Label(root, text="@Hexobro  •  GPT CLIENT.ultra",
                  bg="#041229", fg="#4daeff", font=("Segoe UI", 9))
footer.pack(fill="x", ipady=9)

root.mainloop()