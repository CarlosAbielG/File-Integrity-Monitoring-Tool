import hashlib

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
    