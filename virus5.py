import tkinter as tk
from tkinter import ttk
import random
import time

actions = [
    "Scanning system integrity",
    "Checking security modules",
    "Analyzing startup processes",
    "Verifying system files",
    "Inspecting network activity",
    "Validating permissions",
    "Loading security components",
    "Running deep scan"
]

def log_line():
    return f"[{time.strftime('%H:%M:%S')}] {random.choice(actions)}..."

def update():
    global progress

    text.config(state="normal")
    text.insert("end", log_line() + "\n")
    text.see("end")
    text.config(state="disabled")

    if progress < 100:
        progress += random.randint(0, 2)
        if progress > 100:
            progress = 100

        bar["value"] = progress
        status.set(f"Security scan running... {progress}%")
    else:
        status.set("Finalizing scan... please wait")

    root.after(random.randint(250, 600), update)


# ---------------- UI ---------------- #

BLUE = "#0078D7"

root = tk.Tk()
root.title("Security Scan")
root.attributes("-fullscreen", True)
root.configure(bg=BLUE)

root.lift()
root.attributes("-topmost", True)
root.focus_force()

# HEADER
header = tk.Label(
    root,
    text="SECURITY SCAN CENTER",
    fg="white",
    bg=BLUE,
    font=("Segoe UI", 28, "bold")
)
header.pack(pady=20)

# STATUS
status = tk.StringVar()
status.set("Initializing security scan...")

status_label = tk.Label(
    root,
    textvariable=status,
    fg="white",
    bg=BLUE,
    font=("Segoe UI", 14)
)
status_label.pack()

# PROGRESS BAR STYLE
style = ttk.Style()
style.theme_use("default")
style.configure(
    "Blue.Horizontal.TProgressbar",
    troughcolor="#1b3f8b",
    background="white"
)

progress = 0
bar = ttk.Progressbar(
    root,
    length=900,
    mode="determinate",
    style="Blue.Horizontal.TProgressbar"
)
bar.pack(pady=20)

# LOG BOX (JETZT AUCH BLUE BACKGROUND)
text = tk.Text(
    root,
    bg=BLUE,          # <- geändert
    fg="white",
    font=("Consolas", 12),
    borderwidth=0,
    highlightthickness=0
)
text.pack(fill="both", expand=True, padx=30, pady=20)
text.config(state="disabled")

# FOOTER
footer = tk.Label(
    root,
    text="Security scan in progress. Please do not close this window.",
    fg="white",
    bg=BLUE,
    font=("Segoe UI", 10)
)
footer.pack(pady=10)

def safe_exit(event=None):
    root.destroy()

root.bind("<Escape>", safe_exit)

update()
root.mainloop()