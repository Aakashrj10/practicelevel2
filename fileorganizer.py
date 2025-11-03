import os
import shutil
from pathlib import Path

# set the folder you want to organize
source_folder = Path(r"C:\Users\YourName\Downloads")

# create a dictionary for file type mapping
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": ["..mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx",".xlsx"],
    "Music": [".mp3", "wav", ".aac"],
    "Arcives": [".zip", ".rar", ".tar", ".7z"],
    "Programs": [".exe", ".msi",]

}

# Loop through all files in folder
for file in source_folder.iterdir():
    if file.is_file():
        moved =False
        for folder, extensions in file_types.items():
            if file.suffix.lower() in extensions:
                target_folder = source_folder / folder
                target_folder.mkdir(exist_ok=True)
                shutil.move(str(file), str(target_folder / file.name))
                print(f"Moved {file.name} to {folder} folder.")
                moved = True
                break

        # if file type is not recognized, move to 'Others' folder
        if not moved:
            other_folder =source_folder / "Others"
            other_folder.mkdir(exist_ok=True)
            shutil.move(str(file), str(other_folder / file.name))
            print(f"Moved {file.name} to Others folder.")

print("All files successfully organized.")

