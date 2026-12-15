from pathlib import Path
import re

SONGS_DIR = Path(__file__).parent / "songs"

def read_song_from_file(song_file_name: str) -> list[str]:
    with open(SONGS_DIR / song_file_name, "r", encoding="utf-8") as f:
        return f.read().splitlines()

def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())
