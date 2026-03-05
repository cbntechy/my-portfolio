import tkinter as tk
from tkinter import messagebox, filedialog
from pytubefix import YouTube
from pytubefix.cli import on_progress
import webbrowser

folder_selected = ""

# ----------------- FUNCTIONS -----------------

def select_folder():
    global folder_selected
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        messagebox.showinfo("Folder Selected", f"Saved to:\n{folder_selected}")

def download_video():
    global folder_selected
    url = url_entry.get()

    if not url:
        messagebox.showerror("Error", "Please enter a YouTube URL")
        return

    if not folder_selected:
        messagebox.showerror("Error", "Please select a folder first")
        return

    try:
        yt = YouTube(url, on_progress_callback=on_progress)
        ys = yt.streams.get_highest_resolution()
        ys.download(output_path=folder_selected)
        messagebox.showinfo("Success", "Download Completed Successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Download Failed:\n{e}")

def open_x(event=None):
    webbrowser.open("https://x.com/learnstobuild")

def support_creator():
    webbrowser.open("https://learnstobuild.gumroad.com/coffee")

# ----------------- UI SETUP -----------------

root = tk.Tk()
root.geometry("520x620")
root.title("YouTube Video Downloader")
root.config(bg="#0f172a")  # Dark navy background
root.resizable(False, False)

main_frame = tk.Frame(root, bg="#0f172a")
main_frame.pack(expand=True)

# ----------------- TITLE -----------------

tk.Label(main_frame,
         text="YouTube Video Downloader",
         bg="#0f172a",
         fg="#f8fafc",
         font=("Segoe UI", 20, "bold")).pack(pady=25)

# ----------------- URL ENTRY -----------------

url_entry = tk.Entry(main_frame,
                     width=40,
                     font=("Segoe UI", 14),
                     bg="#1e293b",
                     fg="white",
                     insertbackground="white",
                     relief="flat")
url_entry.pack(pady=15, ipady=8)

# ----------------- BUTTON STYLE -----------------

button_style = {
    "font": ("Segoe UI", 12, "bold"),
    "relief": "flat",
    "width": 25,
    "cursor": "hand2"
}

# Select Folder Button
tk.Button(main_frame,
          text="Select Folder",
          bg="#3b82f6",
          fg="white",
          activebackground="#2563eb",
          command=select_folder,
          **button_style).pack(pady=10)

# Download Button
tk.Button(main_frame,
          text="Download Video",
          bg="#22c55e",
          fg="white",
          activebackground="#16a34a",
          command=download_video,
          **button_style).pack(pady=10)

# ----------------- SUPPORT BUTTON -----------------

tk.Button(main_frame,
          text="❤️ Support Me",
          bg="#f59e0b",
          fg="white",
          activebackground="#d97706",
          command=support_creator,
          **button_style).pack(pady=25)

# ----------------- FOOTER -----------------

footer = tk.Label(main_frame,
                  text="Built with love by @learnstobuild",
                  bg="#0f172a",
                  fg="#94a3b8",
                  cursor="hand2",
                  font=("Segoe UI", 10, "underline"))

footer.pack(side="bottom", pady=20)
footer.bind("<Button-1>", open_x)

root.mainloop()