function C = quadprog_python(H, f, B, b_minus_eps, A, beq)
    % Encapsule et transmet un problème quadratique à Python via JSON

    % Préparer les paramètres
    params.H = H;
    params.f = f;

    if ~isempty(B) && ~isempty(b_minus_eps)
        params.A_ub = B;
        params.b_ub = b_minus_eps;
    end

    if ~isempty(A) && ~isempty(beq)
        params.A_eq = A;
        params.b_eq = beq;
    end

    % Sauvegarder au format JSON
    jsonFilename = fullfile(pwd, 'params.json');
    fid = fopen(jsonFilename, 'w');
    if fid == -1
        error('Impossible de créer le fichier JSON.');
    end
    fprintf(fid, '%s', jsonencode(params));
    fclose(fid);

    % ----------- CHEMIN CORRIGÉ ICI -----------
    pythonScript = fullfile('/home/ismail/Desktop', 'centering 3', 'Program', 'test.py');
    % Commande système : active l'environnement virtuel puis appelle Python
    cmd = sprintf('source ~/cvxpy-env/bin/activate && python "%s" "%s"', pythonScript, jsonFilename);
    % ------------------------------------------

    % Exécuter la commande
    [status, result] = system(cmd);

    if status ~= 0
        warning('Échec du script Python (status %d) :\n%s', status, result);
        C = [];
        return;
    end

    % Rechercher le JSON dans la sortie du script Python
    jsonStart = strfind(result, '[');
    if isempty(jsonStart)
        warning('Aucune structure JSON détectée dans la sortie Python :\n%s', result);
        C = [];
        return;
    end

    jsonStr = result(jsonStart(1):end);

    try
        C = jsondecode(jsonStr);
    catch ME
        warning('Erreur lors du décodage JSON : %s\nSortie brute : %s', ME.message, jsonStr);
        C = [];
    end
end
