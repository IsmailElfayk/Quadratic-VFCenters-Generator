#!/usr/bin/env python3
"""
Main program for Center Generator Quadratic Optimization
Python version of the MATLAB implementation
"""

import sys
import os
import numpy as np
from pathlib import Path

# Add the Functions and Routines directories to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'Functions'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Routines'))

from mesh_reader import mesh_reader
from orth_matrix import orth_matrix
from mem_matrix import mem_matrix
from quadprog_solver import quadprog_python
from mesh_drawer import mesh_drawer
from matrix2str import matrix2str


def main():
    """Main function that replicates the MATLAB main.m functionality"""
    
    # Read mesh files
    print("Reading mesh...")
    m = mesh_reader()
    
    print(f"Mesh loaded: {m['nom']}")
    print(f"Number of elements: {m['nb_ele']}")
    print(f"Number of edges: {m['nb_edge']}")
    print(f"Number of nodes: {m['nb_node']}")
    
    # Generate matrices
    print("Generating orthogonality matrix...")
    A = orth_matrix(m)
    
    print("Generating membership matrix...")
    B, b = mem_matrix(m)
    
    print(f"Matrix A shape: {A.shape}")
    print(f"Matrix B shape: {B.shape}")
    print(f"Vector b shape: {b.shape}")
    
    # Prepare target vector y (concatenation of center coordinates)
    y = np.concatenate([m['centre'][:, 0], m['centre'][:, 1]])
    
    # Number of variables (columns of B)
    n = B.shape[1]
    
    # Define quadratic problem parameters
    H = 2 * np.eye(n)
    f = -2 * y
    
    # Equality constraints (Ax = 0)
    beq = np.zeros(A.shape[0])
    
    # Small epsilon for inequality bound adjustment
    eps = 0.001
    
    print("Solving quadratic optimization problem...")
    # Call Python solver function with adjusted inequality bound
    C = quadprog_python(H, f, B, b - eps, A, beq)
    
    if C is not None:
        # Update mesh centers with optimized values
        m['centre'] = C
        
        print("Optimization completed successfully!")
        print(f"Optimized centers shape: {C.shape}")
        
        # Visualize the mesh
        print("Visualizing mesh...")
        mesh_drawer(m, show_indices=True)
        
        # Generate Center File
        center_path = Path("../Mesh/New_Center")
        with open(center_path, 'w') as fid:
            fid.write("Centers:\n")
            fid.write(matrix2str(C))
        
        print(f"Center file saved to: {center_path}")
        
    else:
        print("Optimization failed!")


if __name__ == "__main__":
    main() 