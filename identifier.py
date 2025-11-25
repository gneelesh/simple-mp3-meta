from shazamio import Shazam
import os

async def identify_song(file_path: str):
    """
    Identifies a song using ShazamIO and extracts comprehensive metadata.
    
    Args:
        file_path (str): Path to the MP3 file.
        
    Returns:
        dict: A dictionary containing comprehensive metadata if found, else None.
    """
    shazam = Shazam()
    try:
        out = await shazam.recognize(file_path)
        
        if not out or 'track' not in out:
            return None
            
        track = out['track']
        
        # Basic info
        title = track.get('title')
        artist = track.get('subtitle')  # Main artist
        
        # Initialize metadata dictionary
        metadata = {
            'title': title,
            'artist': artist,
            'album': None,
            'year': None,
            'genre': None,
            'albumartist': None,
            'length': None
        }
        
        # Extract album, year, label, and other metadata from sections
        if 'sections' in track:
            for section in track['sections']:
                if section.get('type') == 'SONG':
                    for item in section.get('metadata', []):
                        item_title = item.get('title', '').lower()
                        item_text = item.get('text')
                        
                        if item_title == 'album':
                            metadata['album'] = item_text
                        elif item_title == 'released':
                            # Extract year from release date
                            if item_text:
                                # Try to extract 4-digit year
                                import re
                                year_match = re.search(r'\b(19|20)\d{2}\b', item_text)
                                if year_match:
                                    metadata['year'] = year_match.group(0)
                        elif item_title == 'label':
                            metadata['label'] = item_text
        
        # Fallback for album
        if not metadata['album'] and 'album' in track:
            metadata['album'] = track['album']
        
        # Extract genre from genres list
        if 'genres' in track and 'primary' in track['genres']:
            metadata['genre'] = track['genres']['primary']
        
        # Album artist - use main artist as fallback
        metadata['albumartist'] = artist
        
        # Get track duration if available
        if 'duration' in track:
            metadata['length'] = str(track['duration'])  # Duration in seconds
        
        return metadata
        
    except Exception as e:
        print(f"Error identifying {file_path}: {e}")
        return None
