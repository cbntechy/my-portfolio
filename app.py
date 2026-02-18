import select
import tkinter
from tkinter import *
from tkinter import messagebox, filedialog
from pytubefix import YouTube
from pytubefix.cli import on_progress


def select():
        folder_selected = filedialog.askdirectory()



def download():
    url = url_entry.get()
    yt = YouTube(url, on_progress_callback = on_progress)
    ys = yt.streams.get_highest_resolution()
    select()
    ys.download()


root = Tk()
root.geometry("500x500")
root.config(bg="white")
root.title("YOUTUBE VIDEO DOWNLOADER")

LabelFrame = Frame(root, bg="RED", width=500, height=500)
LabelFrame.pack(fill=BOTH, expand=True)

Label(LabelFrame, text="YOUTUBE VIDEO DOWNLOADER",bg="RED", fg="WHITE", font=("Poppins", 20)).pack(pady=20)

url_entry = Entry(LabelFrame, width=50, font=("Poppins", 15))
url_entry.pack(pady=15, padx=0)


Button(LabelFrame, text="Select Folder", activebackground="Red", activeforeground="White", font=("Poppins", 15), justify=CENTER, command=select).pack(pady=20)

Button(LabelFrame, text="Download", activebackground="Red", activeforeground="White", font=("Poppins", 15), justify=CENTER, command=download).pack(pady=20)

root.mainloop()