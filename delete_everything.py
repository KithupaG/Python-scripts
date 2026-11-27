from pathlib import Path
import shutil

target_dir = Path(input("Enter the path of the directory to delete all files and directories: "))

if target_dir.exists() and target_dir.is_dir():
    for item in target_dir.iterdir():
        try:
            if item.is_dir():
                shutil.rmtree(item)
            else:
                item.unlink()
        except Exception as e:
            print(f"Error deleting {item}: {e}")
    print(f"All files and directories in {target_dir} have been deleted.")
else:
    print(f"The directory {target_dir} does not exist or is not a directory.")

# This program deletes everything inside a user specified path