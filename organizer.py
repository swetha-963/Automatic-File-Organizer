import os
import shutil

def organize_folder(target_directory):
    # Map file extensions to their destination folders
    EXTENSION_MAP = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
        'Audio': ['.mp3', '.wav', '.aac', '.flac'],
        'Video': ['.mp4', '.mkv', '.mov', '.avi'],
        'Archives': ['.zip', '.rar', '.tar', '.gz']
    }

    if not os.path.exists(target_directory):
        print("The specified path does not exist.")
        return

    # Scan files in the target directory
    for file_name in os.listdir(target_directory):
        file_path = os.path.join(target_directory, file_name)

        # Ignore directories, scan files only
        if os.path.isdir(file_path):
            continue

        # Extract file extension
        _, file_extension = os.path.splitext(file_name)
        file_extension = file_extension.lower()

        # Find matching folder name
        moved = False
        for folder_name, extensions in EXTENSION_MAP.items():
            if file_extension in extensions:
                dest_folder = os.path.join(target_directory, folder_name)
                
                # Create the category folder if it doesn't exist
                os.makedirs(dest_folder, exist_ok=True)
                
                # Move the file
                shutil.move(file_path, os.path.join(dest_folder, file_name))
                print(f"Moved: {file_name} -> [{folder_name}]")
                moved = True
                break
        
        # If the file extension doesn't match predefined categories, move to 'Others'
        if not moved:
            other_folder = os.path.join(target_directory, 'Others')
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, file_name))
            print(f"Moved: {file_name} -> [Others]")

if __name__ == "__main__":
    print("--- Automatic File Organizer ---")
    user_path = input("Enter the absolute path of the folder to clean up: ").strip()
    organize_folder(user_path)
    print("Sorting process completed!")
