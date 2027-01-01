import hashlib
import os
import json
import sys
import time
import logging
import fnmatch

logging.basicConfig(
    filename="filewatch.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    """Load monitoring settings from config.json."""

    try:
        with open("config.json", "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        print("[WARNING] config.json missing or invalid. Using defaults.")
        return {
            "ignore_patterns": ["*.tmp", ".git"],
            "check_interval": 5
        }


def should_ignore(path, patterns):
    """Check whether a file or folder matches an ignore pattern."""

    parts = path.replace("\\", "/").split("/")

    for pattern in patterns:
        if fnmatch.fnmatch(path, pattern):
            return True

        for part in parts:
            if fnmatch.fnmatch(part, pattern):
                return True

    return False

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
        message = f"File disappeared during scanning: {path}"
        print(f"[WARNING] {message}")
        logging.warning(message)
        return None

    except PermissionError:
        message = f"Permission denied: {path}"
        print(f"[WARNING] {message}")
        logging.warning(message)
        return None

    except OSError as error:
        message = f"Unable to read file {path}: {error}"
        print(f"[WARNING] {message}")
        logging.error(message)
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
    """Build a dictionary of file paths and hashes, excluding ignored paths."""

    snapshot = {}
    config = load_config()
    ignore_patterns = config.get("ignore_patterns", [])

    def handle_scan_error(error):
        message = f"Directory scanning error: {error}"
        print(f"[WARNING] {message}")
        logging.error(message)

    for root, dirs, files in os.walk(
        folder,
        onerror=handle_scan_error
    ):

        relative_root = os.path.relpath(root, folder)

        dirs[:] = [
            directory for directory in dirs
            if not should_ignore(
                os.path.join(relative_root, directory),
                ignore_patterns
            )
        ]

        for filename in files:
            filepath = os.path.join(root, filename)
            relative_path = os.path.relpath(filepath, folder)

            if should_ignore(relative_path, ignore_patterns):
                continue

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


def check_folder(folder):
    """Compare the current folder with the saved baseline."""

    try:
        with open("baseline.json", "r") as file:
            baseline = json.load(file)

    except FileNotFoundError:
        print("[ERROR] Baseline file does not exist. Run baseline first.")
        return

    current = build_snapshot(folder)

    baseline_files = set(baseline.keys())
    current_files = set(current.keys())

    added = current_files - baseline_files
    deleted = baseline_files - current_files
    common = current_files & baseline_files

    modified = []

    for filepath in common:
        if baseline[filepath] != current[filepath]:
            modified.append(filepath)

    print("\n===== FILE INTEGRITY CHECK =====")

    print("\nAdded Files:")
    for filepath in sorted(added):
        print(filepath)

    print("\nModified Files:")
    for filepath in sorted(modified):
        print(filepath)

    print("\nDeleted Files:")
    for filepath in sorted(deleted):
        print(filepath)

    if not added and not modified and not deleted:
        print("\nNo changes detected.")


def watch_folder(folder, interval=5):
    """Continuously monitor a folder for file changes."""

    print("\n===== FILEWATCH MONITOR STARTED =====")
    print(f"Monitoring folder: {folder}")
    print(f"Check interval: {interval} seconds")
    print("Press Ctrl+C to stop monitoring.\n")

    previous = build_snapshot(folder)

    logging.info("File monitoring started.")

    try:
        while True:
            time.sleep(interval)

            current = build_snapshot(folder)

            previous_files = set(previous.keys())
            current_files = set(current.keys())

            added = current_files - previous_files
            deleted = previous_files - current_files
            common = previous_files & current_files

            modified = []

            for filepath in common:
                if previous[filepath] != current[filepath]:
                    modified.append(filepath)

            for filepath in sorted(added):
                message = f"File added: {filepath}"
                print(f"[ALERT] {message}")
                logging.info(message)

            for filepath in sorted(modified):
                message = f"File modified: {filepath}"
                print(f"[ALERT] {message}")
                logging.info(message)

            for filepath in sorted(deleted):
                message = f"File deleted: {filepath}"
                print(f"[ALERT] {message}")
                logging.info(message)

            previous = current

    except KeyboardInterrupt:
        print("\nFileWatch stopped safely.")
        logging.info("File monitoring stopped by user.")

if __name__ == "__main__":

    test_folder = "test_folder"

    if len(sys.argv) > 1 and sys.argv[1] == "baseline":
        save_baseline(test_folder)

    elif len(sys.argv) > 1 and sys.argv[1] == "check":
        check_folder(test_folder)

    elif len(sys.argv) > 1 and sys.argv[1] == "watch":
        config = load_config()
        interval = config.get("check_interval", 5)
        watch_folder(test_folder, interval)

    else:
        scan_folder(test_folder)