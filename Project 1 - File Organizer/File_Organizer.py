import os
import shutil

folder_path = r"."

file_types = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Music": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv"],
    "Documents": [".docx", ".txt", ".xlsx"],
}

for folder in file_types:
    os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    if os.path.isfile(file_path):
        file_ext = os.path.splitext(filename)[1].lower()
        moved = False
        for folder, extensions in file_types.items():
            if file_ext in extensions:
                shutil.move(file_path, os.path.join(folder_path, folder, filename))
                moved = True
                break
        if not moved:
            print(f"No folder for {filename}")