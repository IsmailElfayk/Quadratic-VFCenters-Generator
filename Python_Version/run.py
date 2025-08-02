#!/usr/bin/env python3
"""
Simple run script for the Center Generator Quadratic Optimization
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Run the main program with virtual environment activation"""
    
    # Get the directory of this script
    script_dir = Path(__file__).parent
    program_dir = script_dir / "Program"
    venv_python = script_dir / "venv" / "bin" / "python"
    
    # Check if virtual environment exists
    if not venv_python.exists():
        print("Virtual environment not found. Please run the installation first:")
        print("python3 -m venv venv")
        print("source venv/bin/activate")
        print("pip install -r requirements.txt")
        sys.exit(1)
    
    # Change to program directory and run main.py
    os.chdir(program_dir)
    
    try:
        # Run the main program using the virtual environment Python
        result = subprocess.run([str(venv_python), "main.py"], 
                              capture_output=False, text=True)
        
        if result.returncode != 0:
            print(f"Program exited with code {result.returncode}")
            sys.exit(result.returncode)
            
    except Exception as e:
        print(f"Error running the program: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 