import os
import shutil

source_folder = input("Enter source folder path: ")
destination_folder = input("Enter destination folder path: ")

if not os.path.exists(source_folder):
    print("Source folder not found!")

else:
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    moved = 0

    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            shutil.move(
                os.path.join(source_folder, file),
                os.path.join(destination_folder, file)
            )
            moved += 1

    print(moved, ".jpg files moved successfully!")