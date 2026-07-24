from scanner import scan_folder
import json
BASELINE_FILE = "baseline.json"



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