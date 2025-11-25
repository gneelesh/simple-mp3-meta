import asyncio
import os
import sys
from scanner import scan_directory
from identifier import identify_song
from tagger import update_metadata
from organizer import organize_file
from filename_parser import parse_filename

async def process_file(file_path, destination_root):
    print(f"\n{'='*60}")
    print(f"Processing: {os.path.basename(file_path)}")
    print(f"{'='*60}")
    
    # Identify using Shazam
    metadata = await identify_song(file_path)
    
    # Fallback: Parse filename if Shazam fails
    if not metadata:
        print(f"⚠ Shazam could not identify - trying filename parsing...")
        metadata = parse_filename(file_path)
        
        if metadata:
            print(f"✓ Parsed from filename:")
            print(f"  Title:        {metadata.get('title', 'N/A')}")
            if metadata.get('artist'):
                print(f"  Artist:       {metadata['artist']}")
            if metadata.get('album'):
                print(f"  Album:        {metadata['album']}")
        else:
            print(f"✗ Could not parse filename either - skipping file")
            return None
    
    if metadata:
        if metadata.get('year'):  # Only Shazam provides these
            print(f"✓ Identified Successfully!")
        
        print(f"  Title:        {metadata.get('title', 'N/A')}")
        print(f"  Artist:       {metadata.get('artist', 'N/A')}")
        if metadata.get('album'):
            print(f"  Album:        {metadata['album']}")
        if metadata.get('albumartist'):
            print(f"  Album Artist: {metadata['albumartist']}")
        if metadata.get('year'):
            print(f"  Year:         {metadata['year']}")
        if metadata.get('genre'):
            print(f"  Genre:        {metadata['genre']}")
        
        # Update tags on original file
        update_metadata(file_path, metadata)
        
        # Copy and organize to destination folder
        new_path = organize_file(file_path, metadata, destination_root)
        
        return new_path
    else:
        print(f"✗ Could not identify: {file_path}")
        return None

async def main():
    print("="*60)
    print("MP3 Metadata Updater & Organizer")
    print("="*60)
    
    # Get source directory
    if len(sys.argv) > 1:
        source_dir = sys.argv[1]
    else:
        source_dir = input("Enter the SOURCE directory path to scan: ").strip()
    
    if not os.path.isdir(source_dir):
        print("Invalid source directory path.")
        return
    
    # Get destination directory
    if len(sys.argv) > 2:
        dest_dir = sys.argv[2]
    else:
        dest_dir = input("Enter the DESTINATION directory path: ").strip()
    
    # Create destination if it doesn't exist
    os.makedirs(dest_dir, exist_ok=True)
    
    print(f"\nSource:      {source_dir}")
    print(f"Destination: {dest_dir}")
    print(f"\nScanning source directory...")
    
    mp3_files = scan_directory(source_dir)
    
    if not mp3_files:
        print("No MP3 files found.")
        return
        
    print(f"Found {len(mp3_files)} MP3 files.\n")
    
    processed = 0
    for file_path in mp3_files:
        result = await process_file(file_path, dest_dir)
        if result:
            processed += 1
    
    print(f"\n{'='*60}")
    print(f"Processing Complete!")
    print(f"{'='*60}")
    print(f"Total files found:     {len(mp3_files)}")
    print(f"Successfully processed: {processed}")
    print(f"Skipped:               {len(mp3_files) - processed}")
    print(f"\nOriginal files remain in: {source_dir}")
    print(f"Organized files are in:   {dest_dir}")

if __name__ == "__main__":
    asyncio.run(main())
