#!/usr/bin/env python3
"""
Minimal filesystem watcher for Digital FTE Bronze Tier.
Watches AI_Employee_Vault/Inbox and creates action items in Needs_Action.
"""

import os
import time
from datetime import datetime
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Paths
VAULT_PATH = Path(__file__).parent / "AI_Employee_Vault"
INBOX_PATH = VAULT_PATH / "Inbox"
NEEDS_ACTION_PATH = VAULT_PATH / "Needs_Action"


class InboxHandler(FileSystemEventHandler):
    """Handles new files in the Inbox folder."""

    def on_created(self, event):
        if event.is_directory:
            return

        source_path = Path(event.src_path)
        original_filename = source_path.name
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Create action file in Needs_Action
        action_filename = f"action_{source_path.stem}.md"
        action_path = NEEDS_ACTION_PATH / action_filename

        content = f"""# New File Detected

## Metadata
- **Original File:** {original_filename}
- **Timestamp:** {timestamp}
- **Source Path:** Inbox/{original_filename}

## Status
Pending action.
"""

        action_path.write_text(content)
        print(f"[{timestamp}] Created: {action_path.name}")


def main():
    # Ensure directories exist
    INBOX_PATH.mkdir(parents=True, exist_ok=True)
    NEEDS_ACTION_PATH.mkdir(parents=True, exist_ok=True)

    event_handler = InboxHandler()
    observer = Observer()
    observer.schedule(event_handler, str(INBOX_PATH), recursive=False)

    print(f"Watching: {INBOX_PATH}")
    print("Press Ctrl+C to stop.")

    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nStopped.")

    observer.join()


if __name__ == "__main__":
    main()
