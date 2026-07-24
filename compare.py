from scanner import scan_folder
from baseline import load_baseline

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