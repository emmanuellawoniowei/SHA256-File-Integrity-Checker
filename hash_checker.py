import hashlib
import os
import json
import sys

def hash_file(path):
    """Calculate the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
        return None

    except PermissionError:
        print(f"[ERROR] Permission denied: {path}")
        return None

    except OSError as error:
        print(f"[ERROR] Unable to read file: {error}")
        return None


def scan_folder(folder):
    """Calculate and display hashes of files in a folder."""

    print("\n===== SHA-256 FILE INTEGRITY CHECKER =====\n")

    try:
        for filename in sorted(os.listdir(folder)):
            filepath = os.path.join(folder, filename)

            if os.path.isfile(filepath):
                file_hash = hash_file(filepath)

                if file_hash is not None:
                    print(f"File: {filename}")
                    print(f"SHA-256: {file_hash}")
                    print("-" * 70)

    except FileNotFoundError:
        print("[ERROR] Test folder does not exist.")

    except PermissionError:
        print("[ERROR] Cannot access test folder.")

    except OSError as error:
        print(f"[ERROR] Unable to scan folder: {error}")


def build_snapshot(folder):
    """Build a dictionary of file paths and their SHA-256 hashes."""

    snapshot = {}

    for root, dirs, files in os.walk(folder):
        for filename in files:
            filepath = os.path.join(root, filename)

            relative_path = os.path.relpath(filepath, folder)

            file_hash = hash_file(filepath)

            if file_hash is not None:
                snapshot[relative_path] = file_hash

    return snapshot

def save_baseline(folder):
    """Save the folder snapshot to baseline.json."""

    snapshot = build_snapshot(folder)

    try:
        with open("baseline.json", "w") as file:
            json.dump(snapshot, file, indent=4)

        print("Baseline saved successfully.")
        print(f"Files recorded: {len(snapshot)}")

    except OSError as error:
        print(f"[ERROR] Unable to save baseline: {error}")

if __name__ == "__main__":
    test_folder = "test_folder"

    if len(sys.argv) > 1 and sys.argv[1] == "baseline":
        save_baseline(test_folder)

    else:
        scan_folder(test_folder)