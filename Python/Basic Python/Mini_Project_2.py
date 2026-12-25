import os
import shutil

FILE_PATH = os.path.dirname(os.path.abspath(__file__))  # Folder where this script lives

FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Others': []
}

def organize_files():
    for file_name in os.listdir(FILE_PATH):
        file_path = os.path.join(FILE_PATH, file_name)

        if os.path.isfile(file_path) and file_name not in {"main.py", "tempCodeRunnerFile.py"}:
            file_extension = os.path.splitext(file_name)[1].lower()
            moved = False
            
            for folder, extensions in FILE_TYPES.items():
                if file_extension in extensions:
                    destination_folder = os.path.join(FILE_PATH, folder)
                    if not os.path.exists(destination_folder):
                        os.makedirs(destination_folder)
                    shutil.move(file_path, destination_folder)
                    moved = True
                    break
            
            if not moved:
                others_folder = os.path.join(FILE_PATH, 'Others')
                if not os.path.exists(others_folder):
                    os.makedirs(others_folder)
                shutil.move(file_path, others_folder)

if __name__ == "__main__":
    organize_files()
    print("Files have been organized.✅")