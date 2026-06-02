import os
import shutil
import logging

# Logging setup
logging.basicConfig(
    filename='file_organizer.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

# File categories
file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'PDFs': ['.pdf'],
    'Videos': ['.mp4', '.mkv'],
    'Audio': ['.mp3'],
    'Documents': ['.docx', '.txt']
}

# Ask user for folder path
folder_path = input("Enter folder path to organize: ")

# Check folder exists
if not os.path.exists(folder_path):
    print("Folder does not exist!")
    exit()

# Read files
files = os.listdir(folder_path)

for file in files:

    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get file extension
    _, extension = os.path.splitext(file)

    moved = False

    for folder_name, extensions in file_types.items():

        if extension.lower() in extensions:

            # Create destination folder
            destination_folder = os.path.join(folder_path, folder_name)

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            # Move file
            destination_path = os.path.join(destination_folder, file)

            try:
                shutil.move(file_path, destination_path)

                print(f"Moved: {file} → {folder_name}")

                logging.info(f"Moved {file} to {folder_name}")

            except Exception as e:
                print(f"Error moving {file}: {e}")

                logging.error(f"Error moving {file}: {e}")

            moved = True
            break

    # Files with unknown extensions
    if not moved:

        other_folder = os.path.join(folder_path, "Others")

        if not os.path.exists(other_folder):
            os.makedirs(other_folder)

        destination_path = os.path.join(other_folder, file)

        try:
            shutil.move(file_path, destination_path)

            print(f"Moved: {file} → Others")

            logging.info(f"Moved {file} to Others")

        except Exception as e:
            print(f"Error moving {file}: {e}")

            logging.error(f"Error moving {file}: {e}")

print("\nFile organization completed!")