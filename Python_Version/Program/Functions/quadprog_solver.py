"""
Quadratic programming solver using CVXPY
Python version of the MATLAB quadprog_python.m function
"""

import numpy as np
import cvxpy as cp


def quadprog_python(H, f, A_ub=None, b_ub=None, A_eq=None, b_eq=None):
    """
    Solve the quadratic programming problem:
        min 1/2 x^T H x + f^T x
        subject to:
            A_ub x <= b_ub
            A_eq x == b_eq
            x >= 0
    
    Args:
        H (numpy.ndarray): Quadratic term matrix
        f (numpy.ndarray): Linear term vector
        A_ub (numpy.ndarray, optional): Inequality constraint matrix
        b_ub (numpy.ndarray, optional): Inequality constraint vector
        A_eq (numpy.ndarray, optional): Equality constraint matrix
        b_eq (numpy.ndarray, optional): Equality constraint vector
        
    Returns:
        numpy.ndarray or None: Solution matrix C (reshaped) or None if failed
    """
    n = f.shape[0]
    x = cp.Variable(n)
    
    # Objective function
    objective = cp.Minimize(0.5 * cp.quad_form(x, H) + f.T @ x)
    
    # Constraints
    constraints = []
    
    if A_ub is not None and b_ub is not None:
        constraints.append(A_ub @ x <= b_ub)
    
    if A_eq is not None and b_eq is not None:
        constraints.append(A_eq @ x == b_eq)
    
    # Non-negativity constraint
    constraints.append(x >= 0)
    
    # Create and solve the problem
    prob = cp.Problem(objective, constraints)
    
    try:
        prob.solve()
    except Exception as e:
        print(f"Error during optimization: {e}")
        return None
    
    # Check if solution is optimal
    if prob.status in [cp.OPTIMAL, cp.OPTIMAL_INACCURATE]:
        x_val = x.value
        
        # Reshape solution to center coordinates
        half = n // 2
        C = np.vstack((x_val[:half], x_val[half:])).T
        
        return C
    else:
        print(f"Problem not optimal. Status: {prob.status}")
        return None 