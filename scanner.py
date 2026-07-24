from hasher import compute_file_hash
from pathlib import Path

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