try:
    import shazamio
    print("shazamio imported successfully")
except ImportError as e:
    print(f"Failed to import shazamio: {e}")

try:
    import mutagen
    print("mutagen imported successfully")
except ImportError as e:
    print(f"Failed to import mutagen: {e}")

import shutil
if shutil.which("ffmpeg"):
    print("ffmpeg found")
else:
    print("ffmpeg NOT found")
