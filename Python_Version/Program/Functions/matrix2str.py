"""
Matrix to string conversion utility
Python version of the MATLAB matrix2str.m function
"""

import numpy as np


def matrix2str(C):
    """
    Convert a matrix to string format for file output
    
    Args:
        C (numpy.ndarray): Matrix to convert
        
    Returns:
        str: Matrix in string format
    """
    if C is None:
        return ""
    
    # Ensure C is a numpy array
    C = np.array(C)
    
    # Format each row
    rows = []
    for i in range(C.shape[0]):
        row_str = "  "
        for j in range(C.shape[1]):
            row_str += f"{C[i, j]:.5e}  "
        rows.append(row_str.rstrip())
    
    return "\n".join(rows) 