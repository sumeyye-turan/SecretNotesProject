import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter.filedialog import asksaveasfile, askopenfile
from cryptography.fernet import Fernet
import base64
import hashlib

window = tk.Tk()
window.title("Secret Notes")
window.minsize(width=400, height=600)
window.config(padx=20, pady=20)

#key from password
def generate_key(password: str):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

#save & encrypt note
def save_text():
    title = title_entry.get()
    note = my_text.get("1.0", tk.END).strip()
    password = key_entry.get()

    if not title or not note or not password:
        messagebox.showwarning("Missing Information", "Please fill in the title, note, and password.")
        return

    fernet = Fernet(generate_key(password))
    encrypted_note = fernet.encrypt(note.encode())

    file = asksaveasfile(mode="wb", defaultextension=".txt")
    if file:
        file.write(encrypted_note)
        file.close()
        messagebox.showinfo("Success", "Your note has been encrypted and saved successfully!")

        #clear the boxes
        title_entry.delete(0, tk.END)
        my_text.delete("1.0", tk.END)
        key_entry.delete(0, tk.END)

#decrypt note
def decrypt_text():
    password = key_entry.get()
    if not password:
        messagebox.showwarning("Password Required", "Please enter a password to decrypt the note.")
        return

    file = askopenfile(mode="rb", defaultextension=".txt")
    if file:
        encrypted_note = file.read()
        file.close()
        try:
            fernet = Fernet(generate_key(password))
            decrypted_note = fernet.decrypt(encrypted_note).decode()
            my_text.delete("1.0", tk.END)
            my_text.insert(tk.END, decrypted_note)
            messagebox.showinfo("Success", "The note has been decrypted successfully.")
        except:
            messagebox.showerror("Decryption Failed", "Invalid password or corrupted file.")

#image
image = Image.open("topSecret.jpg")
image = image.resize((150, 130))
image = ImageTk.PhotoImage(image)

image_label = tk.Label(window, image=image)
image_label.pack()

#title
title_label = tk.Label(window, text="Enter your title:")
title_label.pack()
title_entry = tk.Entry(window, width=30)
title_entry.pack()

#text
text_label = tk.Label(window, text="Enter your note:")
text_label.pack()
my_text = tk.Text(window, width=30, height=15)
my_text.pack()

#password
key_label = tk.Label(window, text="Enter your password:")
key_label.pack()
key_entry = tk.Entry(window, show="*", width=30)
key_entry.pack(padx=5, pady=5)

#save&encrypt button
save_button = tk.Button(window, text="Save & Encrypt", command=save_text)
save_button.pack()

#decrypt button
decryption_button = tk.Button(text="Decrypt", command=decrypt_text)
decryption_button.pack(padx=5, pady=5)

window.mainloop()
