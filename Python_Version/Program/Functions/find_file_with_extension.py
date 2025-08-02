"""
File finder utility
Python version of the MATLAB find_file_with_extension.m function
"""

import os
from pathlib import Path


def find_file_with_extension(folder, extension):
    """
    Find a file with a specific extension in a folder
    
    Args:
        folder (str): Folder path to search in
        extension (str): File extension to search for (e.g., 'v.node')
        
    Returns:
        str or None: Full path to the found file, or None if not found
    """
    folder_path = Path(folder)
    
    if not folder_path.exists():
        print(f"Folder {folder} does not exist")
        return None
    
    # Search for files with the specified extension
    for file_path in folder_path.iterdir():
        if file_path.is_file() and file_path.name.endswith(extension):
            return str(file_path)
    
    print(f"No file with extension '{extension}' found in {folder}")
    return None 