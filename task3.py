import os
import shutil

# Source and destination folders
source = "source_folder"
destination = "destination_folder"

# Make sure destination exists
os.makedirs(destination, exist_ok=True)

# Move all .jpg files
for file in os.listdir(source):
    if file.endswith(".jpg"):
        shutil.move(os.path.join(source, file), os.path.join(destination, file))
        print(f"Moved: {file}")

print("✅ All JPG files moved successfully!")
