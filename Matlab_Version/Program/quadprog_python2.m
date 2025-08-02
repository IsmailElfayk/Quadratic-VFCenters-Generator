function x = quadprog_python(H, f, A_ub, b_ub, A_eq, b_eq)
% quadprog_python solves a quadratic programming problem using Python's cvxpy library.
%
% This function minimizes 0.5 * x' * H * x + f' * x
% Subject to:
%   A_ub * x <= b_ub (inequality constraints)
%   A_eq * x == b_eq (equality constraints)
%   x >= 0 (non-negativity constraints)
%
% Inputs:
%   H      : Hessian matrix (n x n, symmetric positive semi-definite)
%   f      : Linear term vector (n x 1)
%   A_ub   : Inequality constraint matrix (m_ub x n)
%   b_ub   : Inequality constraint vector (m_ub x 1)
%   A_eq   : Equality constraint matrix (m_eq x n)
%   b_eq   : Equality constraint vector (m_eq x 1)
%
% Output:
%   x      : Optimal solution vector (n x 1) if found, otherwise empty.

    % Import Python modules
    cvxpy = py.importlib.import_module('cvxpy');
    np = py.importlib.import_module('numpy');

    % Get the number of variables
    n = length(f);
    n_int = int64(n); % Convert to int64 for cvxpy.Variable

    % Convert MATLAB matrices/vectors to NumPy arrays
    H_py = np.array(H);
    f_py = np.array(f(:)); % Ensure f is a column vector

    % Define the optimization variable
    x_var = cvxpy.Variable(n_int);

    % Define the objective function
    % Minimize 0.5 * x' * H * x + f' * x
    objective = cvxpy.Minimize(0.5 * cvxpy.quad_form(x_var, H_py) + f_py.' * x_var);

    % Initialize a Python list for constraints
    constraints = py.list();

    % Add inequality constraints (A_ub * x <= b_ub)
    if ~isempty(A_ub)
        for i = 1:size(A_ub,1)
            A_row = np.array(A_ub(i,:)); % Get each row of A_ub as a NumPy array
            b_val = b_ub(i);
            constraints.append(A_row * x_var <= b_val);
        end
    end

    % Add equality constraints (A_eq * x == b_eq)
    if ~isempty(A_eq)
        for i = 1:size(A_eq,1)
            A_row = np.array(A_eq(i,:)); % Get each row of A_eq as a NumPy array
            b_val = b_eq(i);
            constraints.append(A_row * x_var == b_val);
        end
    end

    % Add non-negativity constraints (x >= 0) for all variables
    for i = 0:n_int-1 % Python indexing starts from 0
        constraints.append(x_var.__getitem__(i) >= 0);
    end

    % Create the CVXPY problem
    problem = cvxpy.Problem(objective, constraints);

    % Solve the problem
    problem.solve();

    % Check the solution status and return the result
    if strcmp(char(problem.status), 'optimal')
        % Convert the Python result back to a MATLAB double array
        x = double(x_var.value);
    else
        % If no optimal solution is found, issue a warning and return empty
        warning('cvxpy did not find an optimal solution. Status: %s', char(problem.status));
        x = [];
    end
end
