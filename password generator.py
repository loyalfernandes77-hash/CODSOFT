import tkinter as tk
import random
import string

# Function
def generate():
    n = int(entry.get())
    chars = string.ascii_letters + string.digits + string.punctuation
    pwd = "".join(random.choice(chars) for i in range(n))
    label.config(text=pwd)

# Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x400")
root.config(bg="skyblue")

tk.Label(root, text="Enter length", bg="skyblue").pack(pady=10)

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Generate Password", command=generate).pack(pady=10)

label = tk.Label(root, text="", bg="skyblue", font=("Times New Roman", 20))
label.pack(pady=20)

root.mainloop()