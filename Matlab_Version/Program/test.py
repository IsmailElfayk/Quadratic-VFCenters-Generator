import os
import sys
import json
import numpy as np
import cvxpy as cp

def quadprog_python(H, f, A_ub=None, b_ub=None, A_eq=None, b_eq=None):
    """
    Résout le problème quadratique :
        min 1/2 x^T H x + f^T x
        sous contraintes :
            A_ub x <= b_ub
            A_eq x == b_eq
            x >= 0
    """
    n = f.shape[0]
    x = cp.Variable(n)

    objective = cp.Minimize(0.5 * cp.quad_form(x, H) + f.T @ x)

    constraints = []

    if A_ub is not None and b_ub is not None:
        constraints.append(A_ub @ x <= b_ub)

    if A_eq is not None and b_eq is not None:
        constraints.append(A_eq @ x == b_eq)

    constraints.append(x >= 0)

    prob = cp.Problem(objective, constraints)

    try:
        prob.solve()
    except Exception as e:
        print(f"Erreur lors de la résolution : {e}")
        return None

    if prob.status in [cp.OPTIMAL, cp.OPTIMAL_INACCURATE]:
        x_val = x.value

        half = n // 2
        C = np.vstack((x_val[:half], x_val[half:])).T

        # No file saving anymore
        return C
    else:
        print(f"Problème non optimal. Statut : {prob.status}")
        return None


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python test.py params.json")
        sys.exit(1)

    json_path = sys.argv[1]

    try:
        with open(json_path, 'r') as f:
            params = json.load(f)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier JSON: {e}")
        sys.exit(1)

    # Convert lists to numpy arrays
    H = np.array(params['H'])
    f = np.array(params['f'])
    A_ub = np.array(params['A_ub']) if params.get('A_ub') is not None else None
    b_ub = np.array(params['b_ub']) if params.get('b_ub') is not None else None
    A_eq = np.array(params['A_eq']) if params.get('A_eq') is not None else None
    b_eq = np.array(params['b_eq']) if params.get('b_eq') is not None else None

    C = quadprog_python(H, f, A_ub, b_ub, A_eq, b_eq)

    if C is not None:
        # Print C as a list to avoid Python numpy default formatting in terminal
        print("Result matrix C:")
        print(C.tolist())
    else:
        print("Pas de solution optimale.")
