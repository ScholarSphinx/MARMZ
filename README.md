# MARMZ

### *Moves And Reorganizes Messy Zones*

> Your Downloads folder is a crime scene. MARMZ is the detective.

MARMZ is a lightweight Python script that silently watches your `\~/Downloads` folder and automatically moves every new file into a clean, categorized subfolder — the moment it lands.

No GUI. No config files. No dependencies outside the Python standard library. Just run it and forget it.

\---

## How It Works

MARMZ polls your Downloads folder every 5 seconds. When a new file appears, it reads the file extension, looks it up in a routing table, and moves it to the right subfolder. If a file with the same name already exists at the destination, MARMZ appends a timestamp rather than overwriting it.

Files that are already present when MARMZ starts are **left untouched** — it only acts on new arrivals.

\---

## Folder Structure

After running MARMZ, your Downloads folder will organize itself like this:

```
\~/Downloads/
├── Images/          → .jpg  .jpeg  .png  .gif  .webp  .svg  .heic  .raw ...
├── Videos/          → .mp4  .mkv  .mov  .avi  .webm ...
├── Audio/           → .mp3  .wav  .flac  .aac  .ogg  .m4a ...
├── PDFs/            → .pdf
├── Documents/       → .docx  .xlsx  .pptx  .txt  .csv  .md  .rtf ...
├── Archives/        → .zip  .rar  .7z  .tar  .gz  .iso ...
├── Installers/      → .exe  .dmg  .msi  .deb  .rpm  .pkg  .appimage
├── Code/            → .py  .js  .ts  .html  .css  .json  .sh  .go  .rs ...
├── Fonts/           → .ttf  .otf  .woff  .woff2
├── Ebooks/          → .epub  .mobi  .azw
├── Torrents/        → .torrent
└── Unsorted/        → anything else
```

\---

## Requirements

* Python 3.10 or later
* No third-party packages — uses only `os`, `shutil`, `pathlib`, `logging`, and `time`

\---

## Installation

Clone or download the script, then simply run it:

```bash
git clone https://github.com/ScholarSphinx/marmz.git
cd marmz
python marmz.py
```

Or if you just have the file:

```bash
python marmz.py
```

\---

## Usage

```
python marmz.py
```

MARMZ will print its banner, confirm the folder it's watching, and start silently organizing. Every move is logged to the terminal with a timestamp.

**Example output:**

```
  ███╗   ███╗ █████╗ ██████╗ ███╗   ███╗███████╗
  ...
  Moves And Reorganizes My Messy Zone

\[14:02:11]  INFO      Watching: /home/you/Downloads
\[14:02:11]  INFO      Scan interval: every 5s
\[14:02:11]  INFO      3 existing file(s) ignored (pre-existing).

\[14:02:31]  INFO      ✓  holiday\_photo.jpg  →  Images/
\[14:02:41]  INFO      ✓  invoice\_march.pdf  →  PDFs/
\[14:02:51]  INFO      ✓  setup.exe          →  Installers/
```

To stop MARMZ, press `Ctrl+C`:

```
\[14:05:00]  INFO      M.A.R.M.Z. stopped. Goodbye!
```

\---

## Run on Startup (Optional)

### macOS / Linux — cron

```bash
crontab -e
```

Add this line to run MARMZ on login:

```
@reboot /usr/bin/python3 /path/to/marmz.py >> /tmp/marmz.log 2>\&1
```

### Windows — Task Scheduler

1. Open **Task Scheduler** → Create Basic Task
2. Set trigger to **At log on**
3. Set action to: `python C:\\path\\to\\marmz.py`

\---

## Customization

All routing lives in the `ROUTING\_TABLE` dictionary near the top of `marmz.py`. Adding a new file type takes one line:

```python
".sketch": "Design",
".fig":    "Design",
```

To change the scan frequency, adjust:

```python
SCAN\_INTERVAL\_SECONDS = 5  # Change to whatever suits you
```

\---

