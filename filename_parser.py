import os
import re

def parse_filename(file_path: str) -> dict:
    """
    Parses metadata from filename when Shazam identification fails.
    
    Supports common patterns:
    - "Artist - Title.mp3"
    - "01 - Artist - Title.mp3"
    - "Track Number. Artist - Title.mp3"
    - "Artist - Album - Title.mp3"
    
    Args:
        file_path (str): Path to the MP3 file.
        
    Returns:
        dict: Dictionary with parsed metadata or None if parsing fails.
    """
    try:
        # Get filename without extension
        filename = os.path.basename(file_path)
        name_without_ext = os.path.splitext(filename)[0]
        
        # Remove leading track numbers (e.g., "01 - ", "1. ", "01. ")
        name_without_ext = re.sub(r'^\d+[\s\.\-]+', '', name_without_ext)
        
        # Try to split by " - " (most common separator)
        parts = [part.strip() for part in name_without_ext.split(' - ')]
        
        metadata = {
            'title': None,
            'artist': None,
            'album': None,
            'year': None,
            'genre': None,
            'albumartist': None,
            'length': None
        }
        
        if len(parts) == 2:
            # Format: "Artist - Title"
            metadata['artist'] = parts[0]
            metadata['title'] = parts[1]
            metadata['albumartist'] = parts[0]
            
        elif len(parts) == 3:
            # Format: "Artist - Album - Title" or "Album - Artist - Title"
            # Heuristic: If first part looks like an album (contains parentheses), use that order
            if '(' in parts[0] or '[' in parts[0]:
                metadata['album'] = parts[0]
                metadata['artist'] = parts[1]
                metadata['title'] = parts[2]
            else:
                # Assume "Artist - Album - Title"
                metadata['artist'] = parts[0]
                metadata['album'] = parts[1]
                metadata['title'] = parts[2]
            metadata['albumartist'] = metadata['artist']
            
        elif len(parts) == 1:
            # Only title available
            metadata['title'] = parts[0]
        
        # Only return if we got at least a title
        if metadata['title']:
            return metadata
        else:
            return None
            
    except Exception as e:
        print(f"Error parsing filename {file_path}: {e}")
        return None
