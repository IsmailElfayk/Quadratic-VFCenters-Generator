"""
Mesh visualization module
Python version of the MATLAB mesh_drawer.m function
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt


def mesh_drawer(m, show_indices=True):
    """
    Visualize a mesh read from the mesh data structure
    
    Args:
        m (dict): Mesh data structure
        show_indices (bool): Whether to show edge and triangle indices
    """
    plt.figure(figsize=(10, 8))
    plt.axis('equal')
    plt.xlabel('x')
    plt.ylabel('y')
    
    # Plot edges
    for i in range(m['nb_edge']):
        edge_DEB = int(m['edge'][i, m['DEB']]) - 1  # Convert to 0-indexed
        edge_FIN = int(m['edge'][i, m['FIN']]) - 1  # Convert to 0-indexed
        
        # Edge endpoint coordinates
        XD = m['node'][edge_DEB, 0]
        YD = m['node'][edge_DEB, 1]
        XF = m['node'][edge_FIN, 0]
        YF = m['node'][edge_FIN, 1]
        
        # Plot edge in blue
        plt.plot([XD, XF], [YD, YF], 'b-', linewidth=1)
        
        # Plot center connections for internal edges
        if m['edge'][i, m['L']] > 0:
            K = int(m['edge'][i, m['K']]) - 1  # Convert to 0-indexed
            L = int(m['edge'][i, m['L']]) - 1  # Convert to 0-indexed
            
            XCK = m['centre'][K, 0]
            YCK = m['centre'][K, 1]
            XCL = m['centre'][L, 0]
            YCL = m['centre'][L, 1]
            
            # Plot center connection in yellow
            plt.plot([XCK, XCL], [YCK, YCL], 'y-', linewidth=1)
        
        # Show edge indices
        if show_indices:
            mid_x = (XD + XF) / 2
            mid_y = (YD + YF) / 2
            plt.text(mid_x, mid_y, str(i + 1), fontsize=8, 
                    ha='center', va='center', color='blue')
    
    # Show triangle center indices
    if show_indices:
        for i in range(m['nb_ele']):
            plt.text(m['centre'][i, 0], m['centre'][i, 1], 
                    str(i + 1), fontsize=10, ha='center', va='center',
                    bbox=dict(boxstyle="circle,pad=0.3", facecolor='red', alpha=0.7))
    
    # Plot nodes
    plt.plot(m['node'][:, 0], m['node'][:, 1], 'ko', markersize=6, label='Nodes')
    
    # Plot centers
    plt.plot(m['centre'][:, 0], m['centre'][:, 1], 'ro', markersize=4, label='Centers')
    
    plt.title(f'Mesh: {m["nom"]}')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save the plot instead of showing it
    plot_path = "../Mesh/mesh_visualization.png"
    plt.savefig(plot_path, dpi=300, bbox_inches='tight')
    plt.close()  # Close the figure to free memory
    
    print(f"Mesh visualization saved to: {plot_path}") 