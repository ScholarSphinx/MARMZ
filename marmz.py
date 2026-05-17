"""
╔══════════════════════════════════════════════════════════╗
║   M.A.R.M.Z.                                             ║
║   Moves And Reorganizes   Messy Zones                    ║
╚══════════════════════════════════════════════════════════╝

Monitors your Downloads folder and automatically sorts
incoming files into categorized subfolders.
"""

import os
import shutil
import time
import logging
from pathlib import Path
from datetime import datetime

# ── Logging setup ──────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s]  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("MARMZ")


# ── Extension → Folder mapping ─────────────────────────────
ROUTING_TABLE: dict[str, str] = {
    # Images
    ".jpg":  "Images", ".jpeg": "Images", ".png":  "Images",
    ".gif":  "Images", ".bmp":  "Images", ".svg":  "Images",
    ".webp": "Images", ".tiff": "Images", ".ico":  "Images",
    ".heic": "Images", ".raw":  "Images",

    # Videos
    ".mp4":  "Videos", ".mkv":  "Videos", ".avi":  "Videos",
    ".mov":  "Videos", ".wmv":  "Videos", ".flv":  "Videos",
    ".webm": "Videos", ".m4v":  "Videos",

    # Audio
    ".mp3":  "Audio",  ".wav":  "Audio",  ".flac": "Audio",
    ".aac":  "Audio",  ".ogg":  "Audio",  ".m4a":  "Audio",
    ".wma":  "Audio",

    # Documents
    ".pdf":  "PDFs",
    ".doc":  "Documents", ".docx": "Documents",
    ".xls":  "Documents", ".xlsx": "Documents",
    ".ppt":  "Documents", ".pptx": "Documents",
    ".txt":  "Documents", ".rtf":  "Documents",
    ".odt":  "Documents", ".ods":  "Documents",
    ".csv":  "Documents", ".md":   "Documents",

    # Archives
    ".zip":  "Archives", ".rar":  "Archives", ".7z":   "Archives",
    ".tar":  "Archives", ".gz":   "Archives",  ".bz2":  "Archives",
    ".xz":   "Archives", ".iso":  "Archives",

    # Installers / Executables
    ".exe":  "Installers", ".msi":  "Installers", ".dmg":  "Installers",
    ".pkg":  "Installers", ".deb":  "Installers", ".rpm":  "Installers",
    ".appimage": "Installers",

    # Code / Dev
    ".py":   "Code", ".js":   "Code", ".ts":   "Code",
    ".html": "Code", ".css":  "Code", ".json": "Code",
    ".xml":  "Code", ".yaml": "Code", ".yml":  "Code",
    ".sh":   "Code", ".bat":  "Code", ".ps1":  "Code",
    ".cpp":  "Code", ".c":    "Code", ".h":    "Code",
    ".java": "Code", ".rs":   "Code", ".go":   "Code",

    # Fonts
    ".ttf":  "Fonts", ".otf":  "Fonts", ".woff": "Fonts", ".woff2": "Fonts",

    # Ebooks
    ".epub": "Ebooks", ".mobi": "Ebooks", ".azw": "Ebooks",

    # Torrents
    ".torrent": "Torrents",
}

UNKNOWN_FOLDER = "Unsorted"
SCAN_INTERVAL_SECONDS = 5


# ── Core logic ─────────────────────────────────────────────

def resolve_downloads_folder() -> Path:
    """Return the user's Downloads folder, with a fallback."""
    downloads = Path.home() / "Downloads"
    if not downloads.exists():
        log.warning("~/Downloads not found — using current directory.")
        downloads = Path.cwd() / "Downloads"
        downloads.mkdir(exist_ok=True)
    return downloads


def ensure_folder(path: Path) -> None:
    """Create a subfolder if it doesn't exist yet."""
    path.mkdir(parents=True, exist_ok=True)


def get_destination(file: Path, base: Path) -> Path:
    """Map a file to its destination folder based on extension."""
    ext = file.suffix.lower()
    folder_name = ROUTING_TABLE.get(ext, UNKNOWN_FOLDER)
    return base / folder_name


def safe_destination(dest_folder: Path, filename: str) -> Path:
    """
    If a file with the same name already exists at the destination,
    append a timestamp to avoid overwriting.
    """
    dest = dest_folder / filename
    if dest.exists():
        stem = Path(filename).stem
        suffix = Path(filename).suffix
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dest = dest_folder / f"{stem}__{timestamp}{suffix}"
    return dest


def sort_file(file: Path, downloads: Path) -> bool:
    """
    Move a single file to the appropriate subfolder.
    Returns True if the file was moved successfully.
    """
    if not file.is_file():
        return False

    dest_folder = get_destination(file, downloads)
    ensure_folder(dest_folder)
    dest = safe_destination(dest_folder, file.name)

    try:
        shutil.move(str(file), str(dest))
        log.info(f"✓  {file.name}  →  {dest_folder.name}/")
        return True
    except PermissionError:
        log.debug(f"  Skipping (still writing): {file.name}")
        return False
    except Exception as e:
        log.error(f"  Failed to move {file.name}: {e}")
        return False


def scan_and_sort(downloads: Path, known_files: set[str]) -> set[str]:
    """
    Scan the Downloads folder for new files and sort them.
    Returns the updated set of known filenames.
    """
    current_files = {
        f.name for f in downloads.iterdir()
        if f.is_file()
    }

    new_files = current_files - known_files

    for name in new_files:
        file = downloads / name
        # Brief pause: let the OS finish writing the file
        time.sleep(0.5)
        if sort_file(file, downloads):
            current_files.discard(name)

    return current_files


def print_banner() -> None:
    banner = r"""
  ███╗   ███╗ █████╗ ██████╗ ███╗   ███╗███████╗
  ████╗ ████║██╔══██╗██╔══██╗████╗ ████║╚══███╔╝
  ██╔████╔██║███████║██████╔╝██╔████╔██║  ███╔╝
  ██║╚██╔╝██║██╔══██║██╔══██╗██║╚██╔╝██║ ███╔╝
  ██║ ╚═╝ ██║██║  ██║██║  ██║██║ ╚═╝ ██║███████╗
  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝
  Moves And Reorganizes Messy Zones
    """
    print(banner)


# ── Entry point ────────────────────────────────────────────

def main() -> None:
    print_banner()

    downloads = resolve_downloads_folder()
    log.info(f"Watching: {downloads}")
    log.info(f"Scan interval: every {SCAN_INTERVAL_SECONDS}s")
    log.info("Press Ctrl+C to stop.\n")

    # Snapshot files already present — don't touch them on first run
    known_files: set[str] = {
        f.name for f in downloads.iterdir() if f.is_file()
    }
    log.info(f"{len(known_files)} existing file(s) ignored (pre-existing).\n")

    try:
        while True:
            known_files = scan_and_sort(downloads, known_files)
            time.sleep(SCAN_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        log.info("\nM.A.R.M.Z. stopped. Goodbye!")


if __name__ == "__main__":
    main()
