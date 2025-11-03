import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

# ---- FILE TYPE MAPPING ----

FILE_TYPES ={
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".7z"],
    "Programs": [".exe", ".msi"],
}

# ---- ORAGNIZE FUNCTION ----
def organize_files():
    if file.is_file():
        moved = False
        for folder_name, extensions in FILE_TYPES.items():
            if file.suffix.lower() in extensions:
                target_folder = source_folder / folder_name
                target_mkdir(exist_ok=True)
                shutil.move(str(file), str(target_folder / file.name))
                status_label.config(text=f"Moved {file.name} to {folder_name} folder.")
                window.update()
                moved = True
                moved_count += 1
                break

            if not moved:
                other = source / "Others"
                other.mkdir(exist_ok=True)
                shutil.move(str(file), str(other / file.name))
                status_label.config(text=f"Moved {file.name} to Others folder.")
                window.update()
                moved_count += 1

    messagebox.showinfo("Done", f"Organized {moved_count} files.")
    status_label.config(text="Organization Complete!")

def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        folder_path.set(folder_selected)
        status_label.config(text=f"Selected folder: {folder_selected}")

# ---- SETUP TKINTER WINDOW ----

window =tk.Tk()
window.title("📁 File Organizer")
window.geometry("500x300")
window.config(bg="#1e1e2f")

folder_path = tk.StringVar()

title = tk.Label(window, text="📁 File Organizer", font=("Arial", 20, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=15)

browse_btn = tk.Button(window, text="Choose Folder", font=("Arial", 12, "bold"), width=18, bg="#3c3c55", fg="white", command=browse_folder)
browse_btn.pack(pady=10)

organize_btn = tk.Button(window, text="Organize Files", font=("Arial", 12, "bold"), width=18, bg="#4e4ea3", fg="white", command=organize_files)
organize_btn.pack(pady=10)

status_label = tk.Label(window, text="Select a folder to organize.", font=("Arial", 12), bg="#1e1e2f", fg="skyblue")
status_label.pack(pady=20)

exit_btn = tk.Button(window, text="Quit", font=("Arial", 10, "bold"), bg="crimson", fg="white", command=window.destroy)
exit_btn.pack(pady=5)

window.mainloop()