# Python File Integrity Monitor (FIM)

A lightweight, zero-dependency Host-Based File Integrity Monitor written in Python. It generates a cryptographic **SHA-256** baseline of a target directory and continuously monitors for unauthorized file creation, modification, or deletion in real time.

## Demo
![FIM Alert Demo](demo.png)

## How It Works
1. **Baseline Generation:** Walks through the target directory (`./test_files`), computes a SHA-256 hash for every file using chunked binary reading, and stores the state in `baseline.json`.
2. **Real-Time Monitoring:** Polls the directory every 3 seconds, recalculates hashes, and compares them against the baseline to flag:
   - `[ALERT - NEW FILE]` — Untrusted files dropped into the directory
   - `[ALERT - MODIFIED]` — Unauthorized edits or file tampering
   - `[ALERT - DELETED]` — Missing or wiped critical files

## How to Run
```bash
# 1. Clone the repository
git clone https://github.com/agentzeero1-cmd/file-integrity-monitor.git
cd file-integrity-monitor

# 2. Run the script
python fim.py
```
- Select **Option 1** first to index `test_files/` and create `baseline.json`.
- Select **Option 2** to start live monitoring, then edit, add, or delete a file inside `test_files/` to trigger alerts.

## Future Improvements
- Export alerts to a structured `.log` or `.csv` file for SIEM ingestion
- Add email or webhook notifications on critical file changes