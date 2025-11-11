import os 
import shutil

def copy_files(source_folder, destination_folder):

    if not os.path.exists(source_folder):
        print("Source folder does not exist. Please check the path.")
        return
    
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"Created desintation folder: {destination_folder}")
        return
    
    for file_name in os.listdir(source_folder):
        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)
        
        #To ensure only files are copied, and not subfolders

        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
            print(f"Copied: {file_name}")
    
    print("\nAll files copied succesfully")

if __name__ == "__main__":
    src = input("Enter source folder path: ")
    dst = input("Enter destination folder path: ")
    copy_files(src, dst)