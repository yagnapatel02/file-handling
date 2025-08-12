import os
import shutil

def create_folder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Folder '{folder_path}' created.")
    else:
        print(f"Folder '{folder_path}' already exists.")

def read_folder(folder_path):
    if os.path.exists(folder_path):
        print(f"Contents of '{folder_path}':")
        for item in os.listdir(folder_path):
            print(item)
    else:
        print(f"Folder '{folder_path}' does not exist.")

def update_folder(old_path, new_path):
    if os.path.exists(old_path):
        os.rename(old_path, new_path)
        print(f"Folder renamed from '{old_path}' to '{new_path}'.")
    else:
        print(f"Folder '{old_path}' does not exist.")

def delete_folder(folder_path):
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
        print(f"Folder '{folder_path}' deleted.")
    else:
        print(f"Folder '{folder_path}' does not exist.")

def menu():
    while True:
        print("\nFolder CRUD Operations:")
        print("1. Create Folder")
        print("2. Read Folder")
        print("3. Update (Rename) Folder")
        print("4. Delete Folder")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            path = input("Enter folder path to create: ")
            create_folder(path)
        elif choice == "2":
            path = input("Enter folder path to read: ")
            read_folder(path)
        elif choice == "3":
            old = input("Enter current folder path: ")
            new = input("Enter new folder path: ")
            update_folder(old, new)
        elif choice == "4":
            path = input("Enter folder path to delete: ")
            delete_folder(path)
        elif choice == "5":
            print("Exiting.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()