import json
import os

CHECKPOINT_FILE = "checkpoint.json"


def save_checkpoint(state):
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump(state, f)


def restore_checkpoint():
    """Load the last saved checkpoint (or a fresh state if none exists)."""
    try:
        with open(CHECKPOINT_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"next_index": 0, "processed": 0, "results": []}


def clear_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        os.remove(CHECKPOINT_FILE)