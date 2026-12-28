
import hashlib
import json
import time
import logging
import sys
import fnmatch
import os
from pathlib import Path

with open("config.json") as f:
    config = json.load(f)

logging.basicConfig(
    filename="filewatch.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def ignored(name):
    return any(fnmatch.fnmatch(name, p)
               for p in config["ignore"])

def scan_error(error):
    logging.warning(str(error))
    print("Warning:", error)

def snapshot():
    data = {}
    errors = []

    def handle_error(error):
        scan_error(error)
        errors.append(error)

    for root, dirs, files in os.walk(
            "test_folder", onerror=handle_error):

        dirs[:] = [d for d in dirs if not ignored(d)]

        for name in files:
            if ignored(name):
                continue

            file = Path(root) / name

            try:
                data[file.as_posix()] = hashlib.sha256(
                    file.read_bytes()).hexdigest()

            except OSError as e:
                handle_error(e)

    return data, errors

def alert(action, file):
    colors = {
        "ADDED": "\033[92m",
        "MODIFIED": "\033[93m",
        "DELETED": "\033[91m"
    }

    message = action + ": " + file

    print(colors[action] + message + "\033[0m")
    logging.info(message)

def watch():
    print("FileWatch Monitoring Started")
    print("Checking every", config["interval"], "seconds")
    print("Press Ctrl+C to stop")

    old = None

    try:
        while True:
            new, errors = snapshot()

            if not errors:
                if old is not None:
                    for f in sorted(new.keys() - old.keys()):
                        alert("ADDED", f)

                    for f in sorted(old.keys() - new.keys()):
                        alert("DELETED", f)

                    for f in sorted(old.keys() & new.keys()):
                        if old[f] != new[f]:
                            alert("MODIFIED", f)

                old = new

            time.sleep(config["interval"])

    except KeyboardInterrupt:
        print("\nMonitoring stopped successfully")
        logging.info("Monitoring stopped")

if __name__ == "__main__":
    if not Path("test_folder").is_dir():
        print("Error: test_folder is missing")

    elif len(sys.argv) == 2 and sys.argv[1] == "watch":
        watch()

    else:
        print("Usage: python filewatch.py watch")
