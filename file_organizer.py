# File Organizer app
# This module provides functions to organize files in a directory.
# version 0.1.0

import os
import shutil
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from tkinter import messagebox

# Create the main application window
root = tk.Tk()
root.title("File Organizer")
root.geometry("600x400")
root.resizable(True, False)
root.configure(bg="#5e5c5c")
text_area = ScrolledText(
    root, wrap=tk.WORD, width=70, height=20, bg="#ffffff", fg="#000000"
)
text_area.pack(pady=20)
text_area.insert(tk.END, "File Organizer started...\n")
root.update()
root.update_idletasks()

# Define folder to organize
target_folder = input("Enter the path of the folder to organize: ")

# Define mapping of file extensions to folder names
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".sh", ".bat"],
}

# Create folders if they don't exist
for folder in file_types.keys():
    folder_path = os.path.join(target_folder, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Organize files
for item in os.listdir(target_folder):
    file_path = os.path.join(target_folder, item)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    _, ext = os.path.splitext(item)

    moved = False
    for folder, extensions in file_types.items():
        if ext.lower() in extensions:
            dest_path = os.path.join(target_folder, folder, item)
            shutil.move(file_path, os.path.join(target_folder, folder, item))
            moved = True
            break

    if not moved:
        print(f"Skipped: {item} (unknown file type)")
