import os
import shutil
import re
from renamer import sanitize_filename

def organize_file(file_path: str, metadata: dict, destination_root: str) -> str:
    """
    Copies and organizes an MP3 file to destination folder by artist.
    
    Args:
        file_path (str): Original file path.
        metadata (dict): Dictionary containing metadata.
        destination_root (str): Root destination directory.
        
    Returns:
        str: New file path in destination, or original path if failed.
    """
    try:
        # Get metadata components with proper None handling
        artist = metadata.get('artist') or 'Unknown Artist'
        title = metadata.get('title') or 'Unknown Title'
        album = metadata.get('album') or None
        
        # Use artist for folder organization
        artist_folder = sanitize_filename(artist)
        
        # Create artist folder in destination
        artist_path = os.path.join(destination_root, artist_folder)
        os.makedirs(artist_path, exist_ok=True)
        
        # Create new filename: "Artist - Title.mp3" or "Artist - Album - Title.mp3" if album exists
        _, ext = os.path.splitext(file_path)
        
        if album:
            # Include album in filename for better organization within artist folder
            album_sanitized = sanitize_filename(album)
            new_filename = f"{artist} - {album_sanitized} - {title}{ext}"
        else:
            new_filename = f"{artist} - {title}{ext}"
        
        new_filename = sanitize_filename(new_filename)
        
        # Full destination path
        dest_file_path = os.path.join(artist_path, new_filename)
        
        # Check if file already exists
        if os.path.exists(dest_file_path):
            print(f"  ⚠ File already exists in destination: {artist_folder}/{new_filename}")
            return dest_file_path
        
        # Copy file to destination
        shutil.copy2(file_path, dest_file_path)
        print(f"  ✓ Copied to: {artist_folder}/{new_filename}")
        
        return dest_file_path
        
    except Exception as e:
        print(f"  ✗ Error organizing file {file_path}: {e}")
        return file_path
