import tkinter  as tk
from tkinter import*
from tkinter import messagebox
import contactinfo
root =tk.Tk(screenName = 'Chukwubuikem Emmanuel Nwite', baseName='Chukwubuikem Emmanuel Nwite')
root.geometry('700x300')
root.config(bg='purple')
root.title('My Portfolio')
def on_contact_click():
    return contactinfo()
Label(root, text='Welcome to My Portfolio', font=('Arial', 16), bg='purple', fg='white', cursor='hand2').pack(pady=20)
Label(root, text='Name: Chukwubuikem Emmanuel Nwite', font=('Arial', 12), bg='purple', fg='white',cursor='hand2' ).pack(pady=5)
Label(root, text='Age: 20', font=('Arial', 12), bg='purple', fg='white', cursor='hand2').pack(pady=5)
Label(root, text='Education: B.Sc. Computer Science', font=('Arial', 12), bg='purple', fg='white', cursor='hand2').pack(pady=5)
Label(root, text='Skills: Python, and, Dart', font=('Arial', 12), bg='purple', fg='white', cursor='hand2').pack(pady=5)
Label(root, text='Hobbies: Reading, Coding, Traveling, Writing', font=('Arial', 12), bg='purple', fg='white', cursor='hand2').pack(pady=5)
Button(root, text='Contact Me', font=('Arial', 12), bg='white', fg='purple', cursor='hand2', command=on_contact_click).pack(pady=20)
root