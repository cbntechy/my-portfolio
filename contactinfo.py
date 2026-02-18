from tkinter import *
import tkinter as tk
root = tk.Tk()
root.title("Contact Information")
root.geometry("400x200")
Label(root, text="Email: chukwubuikemmanuel925@gmail.com", font=("Arial", 12)).pack(pady=10)
Label(root, text="Phone: +234 906 860 3456 ", font=("Arial", 12)).pack(pady=10)
root.mainloop()