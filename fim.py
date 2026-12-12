import hashlib
import json
import os
import time
from datetime import datetime

TARGET_FOLDER = "./test_files"
BASELINE_FILE = "baseline.json"


def calculate_hash(filepath):
    """Creates a unique SHA-256 digital fingerprint for a single file."""
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read the file in small chunks so big files don't crash memory
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()


def scan_folder(folder):
    """Walks through the target folder and maps every file path to its hash."""
    current_files = {}
    for root, _, files in os.walk(folder):
        for filename in files:
            filepath = os.path.join(root, filename)
            # Normalize slashes so Windows and Linux paths stay consistent
            clean_path = os.path.normpath(filepath)
            current_files[clean_path] = calculate_hash(clean_path)
    return current_files


def create_baseline():
    """Saves the 'known good' state of all files into baseline.json."""
    print(f"[*] Scanning '{TARGET_FOLDER}' to build baseline...")
    hashes = scan_folder(TARGET_FOLDER)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=4)
    print(f"[+] Baseline saved to '{BASELINE_FILE}' ({len(hashes)} files indexed).")


def monitor():
    """Continuously compares live files against the saved baseline."""
    if not os.path.exists(BASELINE_FILE):
        print("[!] No baseline found. Run Option 1 first!")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    print(f"\n[*] Monitoring '{TARGET_FOLDER}' every 3 seconds... (Press Ctrl+C to stop)\n")

    try:
        while True:
            time.sleep(3)
            current = scan_folder(TARGET_FOLDER)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # 1. Check for MODIFIED or NEW files
            for filepath, filehash in current.items():
                if filepath not in baseline:
                    print(f"[{timestamp}] [ALERT - NEW FILE] Unauthorized file created: {filepath}")
                    baseline[filepath] = filehash  # Update memory so it doesn't spam you
                elif baseline[filepath] != filehash:
                    print(f"[{timestamp}] [ALERT - MODIFIED] File tampered with: {filepath}")
                    baseline[filepath] = filehash

            # 2. Check for DELETED files
            for filepath in list(baseline.keys()):
                if filepath not in current:
                    print(f"[{timestamp}] [ALERT - DELETED] File was removed: {filepath}")
                    del baseline[filepath]

    except KeyboardInterrupt:
        print("\n[*] Monitoring stopped by user.")


if __name__ == "__main__":
    print("=== Simple Python File Integrity Monitor (FIM) ===")
    print("1. Create new Baseline")
    print("2. Start Monitoring")
    choice = input("Select an option (1 or 2): ").strip()

    if choice == "1":
        create_baseline()
    elif choice == "2":
        monitor()
    else:
        print("Invalid choice. Exiting.")