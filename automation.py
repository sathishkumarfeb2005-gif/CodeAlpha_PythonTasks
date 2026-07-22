import os
import shutil

# Source folder
source_folder = "source_folder"

# Destination folder
destination_folder = "jpg_files"

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Check all files in the source folder
for file in os.listdir(source_folder):

    # Check whether the file is a JPG image
    if file.lower().endswith(".png"):

        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        # Move the file
        shutil.move(source_path, destination_path)

        print(f"Moved: {file}")

print("All PNG files have been moved successfully!")