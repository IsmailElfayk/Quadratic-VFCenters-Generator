# Center Generator Quadratic Optimization

This project implements a quadratic optimization algorithm for generating optimal center positions in triangular mesh elements. The algorithm ensures orthogonality constraints and membership constraints while minimizing a quadratic objective function.

## Project Description

The Center Generator Quadratic Optimization project provides implementations in both MATLAB and Python. The algorithm reads triangular mesh data, generates optimization matrices, solves a quadratic programming problem, and outputs optimized center coordinates.

## Features

- **Mesh Reading**: Reads triangular mesh data from files (nodes, edges, centers)
- **Matrix Generation**: Generates orthogonality and membership matrices for optimization
- **Quadratic Optimization**: Solves the optimization problem using appropriate solvers
- **Visualization**: Provides mesh visualization
- **File Output**: Saves optimized center coordinates to files
- **Cross-Platform**: Available in both MATLAB and Python versions

## Mathematical Formulation

The optimization problem is formulated as:

```
minimize: 1/2 x^T H x + f^T x
subject to: A_eq x = b_eq    (orthogonality constraints)
            A_ub x <= b_ub   (membership constraints)
            x >= 0           (non-negativity)
```

where:
- `x` is the vector of center coordinates
- `H` is the quadratic term matrix
- `f` is the linear term vector
- `A_eq` and `b_eq` define orthogonality constraints
- `A_ub` and `b_ub` define membership constraints

## Project Structure

```
Center_generator_quadratique_optimisation/
├── Matlab_Version/           # MATLAB implementation
│   ├── Mesh/                # Mesh data files
│   ├── Program/             # Main program and functions
│   │   ├── main.m           # Main MATLAB program
│   │   ├── test.py          # Python script for optimization
│   │   └── Functions/       # MATLAB utility functions
│   └── Routines/            # Core MATLAB routines
├── Python_Version/          # Python implementation
│   ├── Mesh/                # Mesh data files
│   ├── Program/             # Main program and functions
│   │   ├── main.py          # Main Python program
│   │   └── Functions/       # Python utility functions
│   ├── Routines/            # Core Python routines
│   ├── venv/                # Python virtual environment
│   ├── requirements.txt     # Python dependencies
│   └── run.py               # Easy run script
└── README.md               # This file
```

## Installation & Usage

### MATLAB Version

#### Prerequisites
- MATLAB (R2018b or later recommended)
- Python 3.8+ with CVXPY (for optimization solver)

#### Setup
1. Ensure Python with CVXPY is installed and accessible from MATLAB
2. The MATLAB version automatically uses the Python virtual environment from the Python version

#### Running
```matlab
cd Matlab_Version/Program
main
```

### Python Version

#### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

#### Installation
1. **Navigate to the Python version:**
   ```bash
   cd Python_Version
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

#### Running
```bash
# Quick start
python run.py

# Manual execution
cd Program
python main.py
```

## Dependencies

### Python Dependencies
- `numpy` >= 1.21.0 - Numerical computing
- `scipy` >= 1.7.0 - Scientific computing
- `cvxpy` >= 1.2.0 - Convex optimization
- `matplotlib` >= 3.5.0 - Plotting and visualization
- `pandas` >= 1.3.0 - Data manipulation

### MATLAB Dependencies
- MATLAB Optimization Toolbox (optional, for alternative solvers)
- Python with CVXPY (for current implementation)

## File Formats

### Node File (`Node_square.1_1`)
```
Node:
  x1  y1
  x2  y2
  ...
```

### Edge File (`Edge_square.1_1`)
```
Edges:
  deb fin K L mes dksigma dlsigma dkl mes_k_deb mes_k_fin mes_l_deb mes_l_fin n_kl_x n_kl_y ns_debfin_x ns_debfin_y label
  ...
```

### Center File (`Center_square.1_1`)
```
Centers:
  x1  y1
  x2  y2
  ...
```

## Output

Both versions generate identical output:

### Console Output
```
Reading mesh...
Mesh loaded: mesh square 1
Number of elements: 4
Number of edges: 8
Number of nodes: 5
Generating orthogonality matrix...
Generating membership matrix...
Matrix A shape: (4, 8)
Matrix B shape: (12, 8)
Vector b shape: (12,)
Solving quadratic optimization problem...
Optimization completed successfully!
Optimized centers shape: (4, 2)
Visualizing mesh...
Center file saved to: ../Mesh/New_Center
```

### Generated Files
- **New_Center**: Optimized center coordinates
- **mesh_visualization.png** (Python only): Mesh visualization image

## Program Flow

1. **Mesh Reading**: Reads mesh data from the `Mesh/` directory
2. **Matrix Generation**: Generates orthogonality matrix A and membership matrix B
3. **Optimization**: Solves the quadratic optimization problem
4. **Visualization**: Displays/saves the mesh with optimized centers
5. **Output**: Saves the optimized center coordinates to `Mesh/New_Center`

## Version Comparison

| Feature | MATLAB Version | Python Version | Status |
|---------|---------------|----------------|---------|
| Mesh Reading | ✅ | ✅ | Complete |
| Matrix Generation | ✅ | ✅ | Complete |
| Optimization | ✅ | ✅ | Complete |
| Visualization | ✅ | ✅ | Complete |
| File Output | ✅ | ✅ | Complete |
| Console Output | ✅ | ✅ | Identical |
| Dependencies | Minimal | Virtual Environment | Both Work |

### Key Differences
- **MATLAB**: Uses Python script for optimization, minimal setup
- **Python**: Self-contained with virtual environment, more portable
- **Output**: Both versions produce identical results and file formats

## Troubleshooting

### Common Issues

1. **Import Errors (Python)**: 
   - Make sure virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

2. **Python Not Found (MATLAB)**:
   - Ensure Python is in system PATH
   - Check that CVXPY is installed

3. **File Not Found**:
   - Ensure mesh files are in the correct `Mesh/` directory
   - Check file permissions

4. **Optimization Failures**:
   - Verify mesh data is valid
   - Check constraint feasibility
   - Ensure CVXPY is properly installed

### Verification

#### Python Version
```bash
cd Python_Version
source venv/bin/activate
python test_installation.py
```

#### MATLAB Version
```matlab
cd Matlab_Version/Program
main
```

## Contributing

Feel free to contribute improvements, bug fixes, or additional features to either implementation.

## License

This project follows the same license as the original MATLAB implementation.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify installation and dependencies
3. Compare outputs between versions
4. Check file formats and permissions 