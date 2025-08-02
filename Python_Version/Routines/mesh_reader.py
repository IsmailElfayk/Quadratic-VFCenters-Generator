"""
Mesh reader module for reading triangular mesh files
Python version of the MATLAB mesh_reader.m function
"""

import numpy as np
import os
from pathlib import Path


def read_data_file(file_path):
    """
    Read data from mesh files (similar to MATLAB's importdata)
    
    Args:
        file_path (str): Path to the data file
        
    Returns:
        tuple: (data, mesh_info) where data is a numpy array
    """
    data = []
    mesh_info = {}
    
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
            
        # Skip header line (e.g., "Node:", "Centers:", "Edges:")
        for line in lines[1:]:
            line = line.strip()
            if line:
                # Split by whitespace and convert to float
                values = [float(x) for x in line.split()]
                data.append(values)
                
        return np.array(data), mesh_info
        
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None, None


def mesh_reader():
    """
    Read mesh files and construct mesh data structure
    
    Returns:
        dict: Mesh data structure containing all necessary information
    """
    # Define file paths
    mesh_dir = Path("../Mesh")
    edge_file = mesh_dir / "Edge_square.1_1"
    center_file = mesh_dir / "Center_square.1_1"
    node_file = mesh_dir / "Node_square.1_1"
    
    # Import edges
    aretes, _ = read_data_file(edge_file)
    if aretes is None:
        raise ValueError(f"Could not read edge file: {edge_file}")
    
    # Import centers
    centres, _ = read_data_file(center_file)
    if centres is None:
        raise ValueError(f"Could not read center file: {center_file}")
    
    # Import nodes
    sommets, _ = read_data_file(node_file)
    if sommets is None:
        raise ValueError(f"Could not read node file: {node_file}")
    
    # Construct matrix of element vertices
    a = aretes
    c = centres
    
    # Build element vertices matrix
    b = []
    for i in range(len(c)):
        v = []
        for j in range(len(a)):
            if a[j, 2] == i + 1 or a[j, 3] == i + 1:  # K or L column (1-indexed in MATLAB)
                v.extend([a[j, 0], a[j, 1]])  # DEB and FIN columns
        # Remove duplicates while preserving order
        v_unique = []
        for val in v:
            if val not in v_unique:
                v_unique.append(val)
        b.append(v_unique)
    
    # Pad with zeros to make rectangular array
    max_len = max(len(row) for row in b)
    b_padded = []
    for row in b:
        padded_row = row + [0] * (max_len - len(row))
        b_padded.append(padded_row)
    
    # Construct mesh data structure
    m = {
        'nom': "mesh square 1",
        'edge': aretes,
        'centre': centres,
        'node': sommets,
        'nb_ele': len(centres),
        'nb_edge': len(aretes),
        'nb_node': len(sommets),
        'ele_sommets': np.array(b_padded),
        
        # Column indices (0-indexed for Python)
        'X': 0,           # X column in a point (node or center)
        'Y': 1,           # Y column in a point
        'DEB': 0,         # start vertex index of an edge
        'FIN': 1,         # end vertex index of an edge
        'K': 2,           # triangle index to the left of the edge
        'L': 3,           # triangle index to the right (or -1 if boundary)
        'MES': 4,         # measure (length) of the edge
        'DKsigma': 5,     # distance from center K to edge center
        'DLsigma': 6,     # distance from center L to edge
        'DKL': 7,         # distance between centers K and L
        'MES_K_DEB': 8,   # area part around K, start side
        'MES_K_FIN': 9,   # area part around K, end side
        'MES_L_DEB': 10,  # area part around L, start side
        'MES_L_FIN': 11,  # area part around L, end side
        'N_KL_X': 12,     # X component of normal between K and L
        'N_KL_Y': 13,     # Y component of normal between K and L
        'NS_DEBFIN_X': 14, # X component of edge normal
        'NS_DEBFIN_Y': 15, # Y component of edge normal
        'LABEL': 16       # edge label (useful for boundary conditions)
    }
    
    return m 