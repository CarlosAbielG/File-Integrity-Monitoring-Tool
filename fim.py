from pathlib import Path
from hasher import compute_file_hash
from scanner import scan_folder
from baseline import load_baseline, save_baseline
from compare import compare_with_baseline


def main_menu():
    while True:
        print("\n======File Inegrity Monitoring Tool======")
        print("1. Verified folder state")
        print("2. Scan folder for any changes")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            folder_path = input("Enter the folder path to create baseline: ")
            
            if Path(folder_path).exists():
                save_baseline(folder_path)
            else:
                print(f"[!] Folder not found: {folder_path}")
        elif choice == "2":
            folder_path = input("Enter the folder path to check for changes: ")
            
            if Path(folder_path).exists():
                compare_with_baseline(folder_path)
            else:
                print(f"[!] Folder not found: {folder_path}")
        
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("[!] Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()
