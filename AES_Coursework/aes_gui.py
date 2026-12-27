
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import base64
import binascii

from aes_core import encrypt_message, decrypt_message


# Create the main application window
root = tk.Tk()
root.title("AES Encryption and Decryption System")
root.geometry("750x700")
root.minsize(600, 550)


# Create the main container
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill="both", expand=True)


# Application heading
heading = ttk.Label(
    main_frame,
    text="AES ENCRYPTION SYSTEM",
    font=("Arial", 20, "bold")
)
heading.pack(pady=10)

subtitle = ttk.Label(
    main_frame,
    text="Secure Message Encryption Using AES-GCM"
)
subtitle.pack(pady=5)


# Secret key input
ttk.Label(
    main_frame,
    text="Enter AES Secret Key (16, 24 or 32 bytes):"
).pack(anchor="w", pady=(15, 5))

key_entry = ttk.Entry(main_frame, show="*", width=60)
key_entry.pack(fill="x", pady=5)


# Plaintext input
ttk.Label(
    main_frame,
    text="Enter Message to Encrypt:"
).pack(anchor="w", pady=(15, 5))

message_input = ScrolledText(
    main_frame,
    height=5,
    wrap="word"
)
message_input.pack(fill="x", pady=5)


# Encryption function
def encrypt_action():

    try:
        key = key_entry.get().encode("utf-8")
        plaintext = message_input.get("1.0", tk.END).strip()

        if not plaintext:
            messagebox.showwarning(
                "Missing Message",
                "Please enter a message."
            )
            return

        ciphertext, nonce, tag = encrypt_message(
            plaintext, key
        )

        ciphertext_var.set(
            base64.b64encode(ciphertext).decode("ascii")
        )

        nonce_var.set(
            base64.b64encode(nonce).decode("ascii")
        )

        tag_var.set(
            base64.b64encode(tag).decode("ascii")
        )

        status_var.set("Encryption successful!")

        messagebox.showinfo(
            "Success",
            "Your message has been encrypted successfully."
        )

    except (ValueError, UnicodeEncodeError) as error:
        messagebox.showerror("Encryption Error", str(error))


# Display encrypted information
ttk.Label(
    main_frame,
    text="Ciphertext:"
).pack(anchor="w", pady=(15, 5))

ciphertext_var = tk.StringVar()

ciphertext_entry = ttk.Entry(
    main_frame,
    textvariable=ciphertext_var,
    state="readonly"
)
ciphertext_entry.pack(fill="x", pady=5)


ttk.Label(
    main_frame,
    text="Nonce:"
).pack(anchor="w", pady=(10, 5))

nonce_var = tk.StringVar()

ttk.Entry(
    main_frame,
    textvariable=nonce_var,
    state="readonly"
).pack(fill="x", pady=5)


ttk.Label(
    main_frame,
    text="Authentication Tag:"
).pack(anchor="w", pady=(10, 5))

tag_var = tk.StringVar()

ttk.Entry(
    main_frame,
    textvariable=tag_var,
    state="readonly"
).pack(fill="x", pady=5)


# Decryption function
def decrypt_action():

    try:
        key = key_entry.get().encode("utf-8")

        ciphertext = base64.b64decode(
            ciphertext_var.get(), validate=True
        )

        nonce = base64.b64decode(
            nonce_var.get(), validate=True
        )

        tag = base64.b64decode(
            tag_var.get(), validate=True
        )

        plaintext = decrypt_message(
            ciphertext, key, nonce, tag
        )

        messagebox.showinfo(
            "Decryption Successful",
            f"Original Message:\n\n{plaintext}"
        )

        status_var.set("Decryption successful!")

    except (ValueError, binascii.Error, UnicodeDecodeError) as error:

        messagebox.showerror(
            "Decryption Failed",
            f"Authentication or decryption failed:\n{error}"
        )

        status_var.set("Security alert: Decryption failed.")


# Create application buttons
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=20)

ttk.Button(
    button_frame,
    text="ENCRYPT MESSAGE",
    command=encrypt_action
).pack(side="left", padx=10)

ttk.Button(
    button_frame,
    text="DECRYPT MESSAGE",
    command=decrypt_action
).pack(side="left", padx=10)


# Status display
status_var = tk.StringVar(value="System ready.")

status_label = ttk.Label(
    main_frame,
    textvariable=status_var,
    foreground="green"
)
status_label.pack(pady=10)


# Start the application
root.mainloop()
