# MP3 Metadata Updater

This tool recursively scans a directory for MP3 files, identifies them using Shazam, and automatically updates their ID3 tags (Title, Artist, Album).

## Prerequisites

1.  **Python 3.7+**
2.  **FFmpeg**: Required for audio processing.

### Installing FFmpeg on Windows

**Option 1: Using winget (Recommended - Windows 10/11)**

Open PowerShell or Command Prompt and run:
```bash
winget install ffmpeg
```

After installation, **close and reopen your terminal** for the PATH changes to take effect.

**Option 2: Using Chocolatey**

If you have [Chocolatey](https://chocolatey.org/) installed:
```bash
choco install ffmpeg
```

**Option 3: Manual Installation**

1.  Download the latest release from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip)
2.  Extract the ZIP file
3.  Move the extracted folder to `C:\ffmpeg`
4.  Add `C:\ffmpeg\bin` to your System PATH:
    *   Press `Win + X` and select "System"
    *   Click "Advanced system settings" → "Environment Variables"
    *   Under "System variables", find `Path` and click "Edit"
    *   Click "New" and add `C:\ffmpeg\bin`
    *   Click OK on all windows
5.  **Close and reopen your terminal**
6.  Verify by running: `ffmpeg -version`

> [!IMPORTANT]
> After installing FFmpeg, you **must close and reopen** your terminal/command prompt for the PATH changes to take effect.

## Installation

### 1. Create a Virtual Environment (Recommended)

A virtual environment keeps your project dependencies isolated from other Python projects.

```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# You should see (venv) in your command prompt
```

To deactivate the virtual environment later, simply run:
```bash
deactivate
```

### 2. Install Dependencies

With the virtual environment activated, install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the script with source and destination directories:

```bash
python main.py "C:\Path\To\Source\Music" "C:\Path\To\Destination"
```

Or run without arguments to be prompted:

```bash
python main.py
```

**What happens:**
1. Scans the **source** directory recursively for MP3 files
2. Identifies each song and updates metadata
3. **Copies** files to the **destination** directory
4. Organizes files into folders by **artist name**
5. Original files remain untouched in the source directory

**Example output structure:**
```
Destination/
├── Queen/
│   ├── Queen - A Night at the Opera - Bohemian Rhapsody.mp3
│   └── Queen - A Night at the Opera - Love of My Life.mp3
├── Shaan & Shantanu Moitra/
│   └── Shaan & Shantanu Moitra - 3 Idiots - Behti Hawa Sa Tha Woh.mp3
└── Unknown Artist/
    └── Unknown Artist - Unidentified Song.mp3
```

## How it works

1.  **Scans** the source directory and all subdirectories for `.mp3` files.
2.  **Identifies** each song using `shazamio` (matches audio fingerprint against Shazam's database).
3.  **Fallback**: If Shazam can't identify the song, parses the filename to extract metadata.
4.  **Extracts comprehensive metadata**: Title, Artist, Album, Album Artist, Year, Genre, Length
5.  **Updates tags** on the original file: Removes subtitle and comments, writes all metadata
6.  **Copies** the file to the destination directory
7.  **Organizes** files into folders by **artist name**
8.  **Renames** files to format: `Artist - Album - Title.mp3` (or `Artist - Title.mp3` if no album)
9.  **Preserves** original files in the source directory

## Features

- ✅ Automatic song identification via audio fingerprinting
- ✅ **Filename parsing fallback** when Shazam can't identify the song
- ✅ Comprehensive metadata extraction (title, artist, album, year, genre)
- ✅ Removes unwanted tags (subtitle, comments)
- ✅ Sets contributing artists and album artist
- ✅ **Copies files from source to destination** (originals preserved)
- ✅ **Organizes by artist** into separate folders
- ✅ Automatic file renaming with sanitized filenames
- ✅ Recursive directory scanning
- ✅ Proper length calculation
