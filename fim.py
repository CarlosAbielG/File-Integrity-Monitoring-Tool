import hashlib
import json
from pathlib import Path

BASELINE_FILE = "baseline.json"

def compute_file_hash(file_path):
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()
    except PermissionError:
        print(f"[!] File not found: {file_path}")
        return None
    
    except FileNotFoundError:
        print(f"[!] File not found: {file_path}")
        return None
    

def scan_folder(folder_path):
    folder = Path(folder_path)
    file_hashes = {}

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(folder))

            file_hash = compute_file_hash(file_path)
            if file_hash:
                file_hashes[relative_path] = file_hash
    return file_hashes


def save_baseline(folder_path):
    baseline = scan_folder(folder_path)

    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)

    print("\n[+] Baseline saved successfully.")
    print(f"[+] Baseline file recorded: {len(baseline)}")


def load_baseline():
    try:
        with open(BASELINE_FILE, "r") as file:
            return json.load(file)
        
    except FileNotFoundError:
        print(f"[!] No baseline found. Create a baseline first")
        return None
    

def compare_with_baseline(folder_path):
    baseline = load_baseline()

    if baseline is None:
        return
    
    current_scan = scan_folder(folder_path)

    baseline_files = set(baseline.keys())
    current_files = set(current_scan.keys())

    deleted_files = baseline_files - current_files
    new_files = current_files - baseline_files
    common_files = baseline_files & current_files

    modified_files = []
    for file_path in common_files:
        if baseline[file_path] != current_scan[file_path]:
            modified_files.append(file_path)

    print("\n========= File Integrity Check Results =========\n")

    if not deleted_files and not new_files and not modified_files:
        print("[+] No changes detected. All files are intact.")
        return
    
    for file_path in modified_files:
        print(f"[!] Modified: {file_path}")
    
    for file_path in new_files:
        print(f"[!] New: {file_path}")
    
    for file_path in deleted_files:
        print(f"[!] Deleted: {file_path}")
    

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
