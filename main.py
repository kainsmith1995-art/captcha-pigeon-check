from pathlib import Path

# Keep the joke in the machine's own polite, pigeon-level voice.
Path("/output/entry.txt").write_text(
    "Select every square containing a traffic light. Miss one and I'll assume you're a very confident pigeon.",
    encoding="utf-8",
)
