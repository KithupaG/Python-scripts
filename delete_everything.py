from pathlib import Path
import shutil
import os

target_dir = Path(input("Enter the path of the directory to delete all files and directories: "))

if os.path.exists(target_dir) and os.path.isdir(target_dir):
    for root, dirs, files in os.walk(target_dir, topdown=False):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                os.remove(file_path)
                print(f"Deleted file: {file_path}")
            except Exception as e:
                print(f"Error deleting file {file_path}: {e}")
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            try:
                os.rmdir(dir_path)
            except Exception as e:
                print(f"Error deleting directory {dir_path}: {e}")
    print(f"All files and directories in {target_dir} have been deleted.")
else:
    print(f"The specified path {target_dir} does not exist or is not a directory.")

# This program deletes everything inside a user specified path