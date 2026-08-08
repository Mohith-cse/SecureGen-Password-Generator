import tkinter as tk
from tkinter import messagebox
import string
import secrets
import math


# =========================
# PASSWORD GENERATOR
# =========================

def generate_password():
    try:
        length = int(length_var.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid password length.")
        return

    if length < 8:
        messagebox.showwarning(
            "Password Too Short",
            "Password length must be at least 8 characters."
        )
        return

    if length > 128:
        messagebox.showwarning(
            "Password Too Long",
            "Password length cannot exceed 128 characters."
        )
        return

    # Build character pool based on user selections
    pools = []

    if uppercase_var.get():
        pools.append(string.ascii_uppercase)

    if lowercase_var.get():
        pools.append(string.ascii_lowercase)

    if numbers_var.get():
        pools.append(string.digits)

    if symbols_var.get():
        pools.append(string.punctuation)

    if not pools:
        messagebox.showwarning(
            "No Character Type",
            "Please select at least one character type."
        )
        return

    # Check that requested length is enough
    if length < len(pools):
        messagebox.showwarning(
            "Length Too Short",
            "Increase the password length to include all selected character types."
        )
        return

    # Guarantee at least one character from every selected category
    password_characters = [
        secrets.choice(pool)
        for pool in pools
    ]

    # Combine all selected pools
    character_pool = ''.join(pools)

    # Fill remaining positions
    remaining = length - len(password_characters)

    password_characters.extend(
        secrets.choice(character_pool)
        for _ in range(remaining)
    )

    # Securely shuffle password
    secrets.SystemRandom().shuffle(password_characters)

    password = ''.join(password_characters)

    # Display password
    password_var.set(password)

    # Calculate entropy
    pool_size = len(character_pool)

    entropy = length * math.log2(pool_size)

    entropy_var.set(f"{entropy:.2f} bits")

    # Calculate strength
    if entropy >= 100:
        strength = "VERY STRONG"
    elif entropy >= 70:
        strength = "STRONG"
    elif entropy >= 50:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    strength_var.set(strength)


# =========================
# COPY PASSWORD
# =========================

def copy_password():
    password = password_var.get()

    if not password:
        messagebox.showinfo(
            "Nothing to Copy",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    status_var.set("✓ Password copied to clipboard")


# =========================
# SHOW / HIDE PASSWORD
# =========================

def toggle_password():
    if password_entry.cget("show") == "":
        password_entry.config(show="•")
        show_button.config(text="👁")
    else:
        password_entry.config(show="")
        show_button.config(text="🙈")


# =========================
# RESET
# =========================

def reset_generator():
    length_var.set("16")

    uppercase_var.set(True)
    lowercase_var.set(True)
    numbers_var.set(True)
    symbols_var.set(True)

    password_var.set("")
    entropy_var.set("--")
    strength_var.set("Not Generated")
    status_var.set("Ready to generate a secure password")


# =========================
# MAIN WINDOW
# =========================

root = tk.Tk()

root.title("SecureGen - Password Security Generator")
root.geometry("700x650")
root.resizable(False, False)

# Background
root.configure(bg="#0f172a")


# =========================
# COLORS
# =========================

BG = "#0f172a"
CARD = "#1e293b"
CARD2 = "#334155"
TEXT = "#f8fafc"
MUTED = "#94a3b8"
ACCENT = "#38bdf8"
GREEN = "#22c55e"
BUTTON = "#0284c7"


# =========================
# VARIABLES
# =========================

length_var = tk.StringVar(value="16")

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

password_var = tk.StringVar()
entropy_var = tk.StringVar(value="--")
strength_var = tk.StringVar(value="Not Generated")

status_var = tk.StringVar(
    value="Ready to generate a secure password"
)


# =========================
# HEADER
# =========================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=(25, 10))

title = tk.Label(
    header,
    text="🔐 SECUREGEN",
    font=("Segoe UI", 28, "bold"),
    bg=BG,
    fg=ACCENT
)

title.pack()

subtitle = tk.Label(
    header,
    text="Smart Password Security Generator",
    font=("Segoe UI", 11),
    bg=BG,
    fg=MUTED
)

subtitle.pack(pady=(3, 0))


# =========================
# MAIN CARD
# =========================

card = tk.Frame(
    root,
    bg=CARD,
    padx=30,
    pady=25
)

card.pack(
    padx=35,
    pady=15,
    fill="both",
    expand=True
)


# =========================
# LENGTH
# =========================

tk.Label(
    card,
    text="PASSWORD LENGTH",
    font=("Segoe UI", 10, "bold"),
    bg=CARD,
    fg=MUTED
).pack(anchor="w")

length_frame = tk.Frame(card, bg=CARD)
length_frame.pack(fill="x", pady=(5, 20))

length_entry = tk.Entry(
    length_frame,
    textvariable=length_var,
    font=("Segoe UI", 14, "bold"),
    width=8,
    justify="center",
    bg=CARD2,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)

length_entry.pack(side="left")

tk.Label(
    length_frame,
    text=" characters  (8 - 128)",
    font=("Segoe UI", 10),
    bg=CARD,
    fg=MUTED
).pack(side="left", padx=10)


# =========================
# CHARACTER OPTIONS
# =========================

tk.Label(
    card,
    text="CHARACTER TYPES",
    font=("Segoe UI", 10, "bold"),
    bg=CARD,
    fg=MUTED
).pack(anchor="w")


options_frame = tk.Frame(card, bg=CARD)
options_frame.pack(fill="x", pady=10)


def create_checkbox(text, variable, row, column):

    checkbox = tk.Checkbutton(
        options_frame,
        text=text,
        variable=variable,
        font=("Segoe UI", 10),
        bg=CARD,
        fg=TEXT,
        selectcolor=CARD2,
        activebackground=CARD,
        activeforeground=TEXT
    )

    checkbox.grid(
        row=row,
        column=column,
        sticky="w",
        padx=(0, 35),
        pady=5
    )


create_checkbox("Uppercase A-Z", uppercase_var, 0, 0)
create_checkbox("Lowercase a-z", lowercase_var, 0, 1)
create_checkbox("Numbers 0-9", numbers_var, 1, 0)
create_checkbox("Symbols !@#$", symbols_var, 1, 1)


# =========================
# PASSWORD DISPLAY
# =========================

tk.Label(
    card,
    text="GENERATED PASSWORD",
    font=("Segoe UI", 10, "bold"),
    bg=CARD,
    fg=MUTED
).pack(anchor="w", pady=(15, 5))


password_frame = tk.Frame(card, bg=CARD2)
password_frame.pack(fill="x")


password_entry = tk.Entry(
    password_frame,
    textvariable=password_var,
    font=("Consolas", 14, "bold"),
    bg=CARD2,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    show="•"
)

password_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=12,
    pady=10
)


show_button = tk.Button(
    password_frame,
    text="👁",
    command=toggle_password,
    font=("Segoe UI", 11),
    bg=CARD2,
    fg=TEXT,
    activebackground=CARD2,
    activeforeground=TEXT,
    relief="flat",
    cursor="hand2"
)

show_button.pack(side="right", padx=5)


copy_button = tk.Button(
    password_frame,
    text="📋",
    command=copy_password,
    font=("Segoe UI", 11),
    bg=CARD2,
    fg=TEXT,
    activebackground=CARD2,
    activeforeground=TEXT,
    relief="flat",
    cursor="hand2"
)

copy_button.pack(side="right", padx=5)


# =========================
# SECURITY INFO
# =========================

info_frame = tk.Frame(card, bg=CARD)
info_frame.pack(fill="x", pady=20)


# Strength

strength_box = tk.Frame(info_frame, bg=CARD2)
strength_box.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)


tk.Label(
    strength_box,
    text="STRENGTH",
    font=("Segoe UI", 9, "bold"),
    bg=CARD2,
    fg=MUTED
).pack(pady=(10, 2))


tk.Label(
    strength_box,
    textvariable=strength_var,
    font=("Segoe UI", 13, "bold"),
    bg=CARD2,
    fg=GREEN
).pack(pady=(0, 10))


# Entropy

entropy_box = tk.Frame(info_frame, bg=CARD2)
entropy_box.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(8, 0)
)


tk.Label(
    entropy_box,
    text="ENTROPY",
    font=("Segoe UI", 9, "bold"),
    bg=CARD2,
    fg=MUTED
).pack(pady=(10, 2))


tk.Label(
    entropy_box,
    textvariable=entropy_var,
    font=("Segoe UI", 13, "bold"),
    bg=CARD2,
    fg=ACCENT
).pack(pady=(0, 10))


# =========================
# BUTTONS
# =========================

button_frame = tk.Frame(card, bg=CARD)
button_frame.pack(fill="x", pady=(5, 10))


generate_button = tk.Button(
    button_frame,
    text="🔄  GENERATE PASSWORD",
    command=generate_password,
    font=("Segoe UI", 11, "bold"),
    bg=BUTTON,
    fg="white",
    activebackground=ACCENT,
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=12
)

generate_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 5)
)


reset_button = tk.Button(
    button_frame,
    text="↺  RESET",
    command=reset_generator,
    font=("Segoe UI", 11, "bold"),
    bg=CARD2,
    fg=TEXT,
    activebackground="#475569",
    activeforeground=TEXT,
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=12
)

reset_button.pack(
    side="right",
    padx=(5, 0)
)


# =========================
# STATUS
# =========================

tk.Label(
    card,
    textvariable=status_var,
    font=("Segoe UI", 9),
    bg=CARD,
    fg=MUTED
).pack(pady=(5, 0))


# =========================
# FOOTER
# =========================

tk.Label(
    root,
    text="SecureGen • Built with Python • Uses cryptographically secure randomness",
    font=("Segoe UI", 8),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 15))


# =========================
# START APPLICATION
# =========================

root.mainloop()