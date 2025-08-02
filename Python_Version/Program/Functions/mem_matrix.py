"""
Membership matrix generation
Python version of the MATLAB mem_matrix.m function
"""

import numpy as np


def mem_matrix(m):
    """
    Generate membership matrix B and vector b for the optimization problem
    
    Args:
        m (dict): Mesh data structure
        
    Returns:
        tuple: (B, b) where B is the membership matrix and b is the constraint vector
    """
    edgeM = m['edge']
    N = m['nb_ele']
    
    # Initialize matrices
    B = np.zeros((m['nb_ele'] * 3, m['nb_ele'] * 2))
    b = np.zeros(m['nb_ele'] * 3)
    
    i = 0
    j = 0
    
    while i < edgeM.shape[0]:
        K = int(edgeM[i, m['K']]) - 1  # Convert to 0-indexed
        L = int(edgeM[i, m['L']]) - 1  # Convert to 0-indexed
        DEB = int(edgeM[i, m['DEB']]) - 1  # Convert to 0-indexed
        FIN = int(edgeM[i, m['FIN']]) - 1  # Convert to 0-indexed
        
        # Check if edge is not horizontal or vertical
        if (m['node'][DEB, 0] != m['node'][FIN, 0] and 
            m['node'][DEB, 1] != m['node'][FIN, 1]):
            
            # Calculate slope and intercept
            a = ((m['node'][DEB, 1] - m['node'][FIN, 1]) / 
                 (m['node'][DEB, 0] - m['node'][FIN, 0]))
            b2 = m['node'][DEB, 1] - a * m['node'][DEB, 0]
            
            # Check position of center K relative to the line
            if m['centre'][K, 1] > m['centre'][K, 0] * a + b2:
                B[j, K] = a
                B[j, K + N] = -1
                b[j] = -b2
            else:
                B[j, K] = -a
                B[j, K + N] = 1
                b[j] = b2
            
            # Handle triangle L if it exists (not boundary)
            if L >= 0:
                j += 1
                if m['centre'][L, 1] > m['centre'][L, 0] * a + b2:
                    B[j, L] = a
                    B[j, L + N] = -1
                    b[j] = -b2
                else:
                    B[j, L] = -a
                    B[j, L + N] = 1
                    b[j] = b2
        
        else:
            # Handle horizontal and vertical edges
            if m['node'][DEB, 0] == m['node'][FIN, 0]:  # Vertical edge
                if m['centre'][K, 0] > m['node'][DEB, 0]:
                    B[j, K] = -1
                    b[j] = -m['node'][DEB, 0]
                else:
                    B[j, K] = 1
                    b[j] = m['node'][DEB, 0]
                
                # Handle triangle L if it exists
                if L >= 0:
                    j += 1
                    if m['centre'][L, 0] > m['node'][DEB, 0]:
                        B[j, L] = -1
                        b[j] = -m['node'][DEB, 0]
                    else:
                        B[j, L] = 1
                        b[j] = m['node'][DEB, 0]
            
            if m['node'][DEB, 1] == m['node'][FIN, 1]:  # Horizontal edge
                if m['centre'][K, 1] > m['node'][DEB, 1]:
                    B[j, K + N] = -1
                    b[j] = -m['node'][DEB, 1]
                else:
                    B[j, K + N] = 1
                    b[j] = m['node'][DEB, 1]
                
                # Handle triangle L if it exists
                if L >= 0:
                    j += 1
                    if m['centre'][L, 1] > m['node'][DEB, 1]:
                        B[j, L + N] = -1
                        b[j] = -m['node'][DEB, 1]
                    else:
                        B[j, L + N] = 1
                        b[j] = m['node'][DEB, 1]
        
        i += 1
        j += 1
    
    # Trim matrices to actual size used
    B = B[:j, :]
    b = b[:j]
    
    return B, b 