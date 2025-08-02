"""
Orthogonality matrix generation
Python version of the MATLAB orth_matrix.m function
"""

import numpy as np


def orth_matrix(m):
    """
    Generate orthogonality matrix A for the optimization problem
    
    Args:
        m (dict): Mesh data structure
        
    Returns:
        numpy.ndarray: Orthogonality matrix A
    """
    edgeM = m['edge']
    internEdgeIndex = []
    
    # Determine internal edges (where LABEL == 0)
    for i in range(edgeM.shape[0]):
        if edgeM[i, m['LABEL']] == 0:
            internEdgeIndex.append(i)
    
    N = m['nb_ele']
    A = np.zeros((len(internEdgeIndex), N * 2))
    
    for i, edgeIndex in enumerate(internEdgeIndex):
        K = int(edgeM[edgeIndex, m['K']]) - 1  # Convert to 0-indexed
        L = int(edgeM[edgeIndex, m['L']]) - 1  # Convert to 0-indexed
        DEB = int(edgeM[edgeIndex, m['DEB']]) - 1  # Convert to 0-indexed
        FIN = int(edgeM[edgeIndex, m['FIN']]) - 1  # Convert to 0-indexed
        
        # Check if edge is not horizontal or vertical
        if (m['node'][DEB, 0] != m['node'][FIN, 0] and 
            m['node'][DEB, 1] != m['node'][FIN, 1]):
            
            # Calculate slope
            a = ((m['node'][DEB, 1] - m['node'][FIN, 1]) / 
                 (m['node'][DEB, 0] - m['node'][FIN, 0]))
            
            A[i, K + N] = 1
            A[i, L + N] = -1
            A[i, K] = 1 / a
            A[i, L] = -1 / a
            
        else:
            # Handle horizontal and vertical edges
            if m['node'][DEB, 0] == m['node'][FIN, 0]:  # Vertical edge
                A[i, K + N] = 1
                A[i, L + N] = -1
                
            if m['node'][DEB, 1] == m['node'][FIN, 1]:  # Horizontal edge
                A[i, K] = 1
                A[i, L] = -1
    
    return A 