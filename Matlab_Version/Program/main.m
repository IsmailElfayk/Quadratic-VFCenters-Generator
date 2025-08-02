close all;
clc;
addpath('Functions');
addpath('../Routines') 
%-------test

% Read mesh files
folder = './../Mesh';

fprintf('Reading mesh...\n');

% Vnode_file = find_file_with_extension(folder, 'v.node');
% 
% Vnode = read_node_file(Vnode_file)
m = mesh_reader();


%================

fprintf('Mesh loaded: %s\n', m.nom);
fprintf('Number of elements: %d\n', m.nb_ele);
fprintf('Number of edges: %d\n', m.nb_edge);
fprintf('Number of nodes: %d\n', m.nb_node);

fprintf('Generating orthogonality matrix...\n');
A = orth_matrix(m);

fprintf('Generating membership matrix...\n');
[B,b] = mem_matrix(m);
%-------
% resolution de systeme 






% y est le vecteur cible (concatenation des coordonnées centres)
% Prepare vector y by stacking x and y coordinates from m.centre
y = [m.centre(:,1); m.centre(:,2)];

% Number of variables (columns of B)
n = size(B, 2);

% Define quadratic problem parameters
H = 2 * eye(n);
f = -2 * y;

% Equality constraints (Ax = 0)
beq = zeros(size(A, 1), 1);

fprintf('Matrix A shape: (%d, %d)\n', size(A, 1), size(A, 2));
fprintf('Matrix B shape: (%d, %d)\n', size(B, 1), size(B, 2));
fprintf('Vector b shape: (%d,)\n', size(b, 1));

% Small epsilon for inequality bound adjustment
eps = 0.001;

fprintf('Solving quadratic optimization problem...\n');
% Call Python solver function with adjusted inequality bound
C = quadprog_python(H, f, B, b - eps, A, beq);

if ~isempty(C)
    % Update mesh centers with optimized values
    m.centre = C;
    
    fprintf('Optimization completed successfully!\n');
    fprintf('Optimized centers shape: (%d, %d)\n', size(C, 1), size(C, 2));
    
    fprintf('Visualizing mesh...\n');
    mesh_drawer(m, 0)
else
    fprintf('Optimization failed!\n');
    return;
end
% mesh_drawer(m,Vnode, 0)

        %% Generate Center File
        center_path = fullfile("../Mesh", sprintf('New_Center'));
        fid = fopen(center_path, 'w');
        assert(fid ~= -1, 'Failed to open center file');
        fprintf(fid, 'Centers:\n');
        fprintf(fid, matrix2str(C));
        fclose(fid);
        
        fprintf('Center file saved to: %s\n', center_path);