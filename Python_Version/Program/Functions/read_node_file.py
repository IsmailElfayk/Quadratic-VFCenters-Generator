"""
Node file reader utility
Python version of the MATLAB read_node_file.m function
"""

import numpy as np
from pathlib import Path


def read_node_file(file_path):
    """
    Read a node file and return the node data
    
    Args:
        file_path (str): Path to the node file
        
    Returns:
        numpy.ndarray: Node coordinates
    """
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
        
        # Skip header line
        data = []
        for line in lines[1:]:
            line = line.strip()
            if line:
                values = [float(x) for x in line.split()]
                data.append(values)
        
        return np.array(data)
        
    except Exception as e:
        print(f"Error reading node file {file_path}: {e}")
        return None 