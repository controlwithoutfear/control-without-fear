%% Video #2 - Algebra esencial para control (Control Without Fear)
% Objetivo: despejar, multiplicar polinomios, dividirlos y calcular raices, y comprobar cada numero del video.
% Requisitos: solo MATLAB base (no hace falta ninguna toolbox). Tambien corre en GNU Octave.
% Como ejecutar: guardar como algebra_polinomios.m y presionar Run.
% Errores posibles: "Undefined function polyval" casi nunca ocurre; si lo ves, revisa que el
%                   archivo no se llame igual que una funcion (por ejemplo roots.m).
% Resultado esperado (se ve en la ventana de comandos):
%   y = 0.8889 ; u = 50 % ; [1 3 2] ; [1 3 7 5] ; p(2) = 60 ; raices -1 -2 -3 ; 2 +/- ...
clear; clc; close all

%% 1. Despejar: lazo cerrado proporcional (los numeros del Video #1)
K  = 0.8;  Kp = 10;  r = 1;
% y = Kp*K*(r - y)  ->  y*(1 + Kp*K) = Kp*K*r  ->  y = Kp*K*r/(1 + Kp*K)
y = Kp*K*r/(1 + Kp*K);
fprintf('y = %.4f   error e = %.4f\n', y, r - y);

% Calefactor necesario para pasar de 20 a 30 grados con K = 0.2 grados por cada 1 %
K_c = 0.2;  T_amb = 20;  T_set = 30;
u = (T_set - T_amb)/K_c;
fprintf('u = %.1f %%\n', u);

%% 2. Polinomios: el vector guarda los coeficientes, del termino de mayor grado al de menor
p1 = conv([1 1], [1 2]);          % (s+1)(s+2)
p2 = conv([1 1], [1 2 5]);        % (s+1)(s^2+2s+5)
disp('(s+1)(s+2)        :'); disp(p1)
disp('(s+1)(s^2+2s+5)   :'); disp(p2)

p3 = [1 6 11 6];                  % s^3 + 6 s^2 + 11 s + 6
fprintf('p(2) = %d\n', polyval(p3, 2));

[q, resto] = deconv(p3, [1 1]);   % dividir entre (s+1)
disp('cociente :'); disp(q)
disp('residuo  :'); disp(resto)

%% 3. Raices
disp('raices de s^2+5s+6  :'); disp(roots(q).')
disp('raices de p(s)      :'); disp(roots(p3).')

% Los tres casos de la cuadratica (discriminante D = b^2 - 4ac)
casos = {[1 3 2], [1 2 1], [1 2 5]};
for k = 1:numel(casos)
    c = casos{k};
    D = c(2)^2 - 4*c(1)*c(3);
    rr = roots(c);
    fprintf('D = %3d   raices: %s   suma = %.1f   producto = %.1f\n', D, mat2str(rr.', 4), real(sum(rr)), real(prod(rr)));
end

%% 4. Como se mueven las raices de s^2 + 2s + K al cambiar K
fprintf('\n   K   raices\n');
for Kv = [0.5 1 2 5 10]
    fprintf('%4.1f   %s\n', Kv, mat2str(roots([1 2 Kv]).', 4));
end

%% 5. Grafica: raices como cruces con el eje
s = linspace(-4, 2, 400);
figure('Color','w');
plot(s, polyval([1 3 2], s), 'LineWidth', 2); hold on
plot(s, polyval([1 2 1], s), 'LineWidth', 2);
plot(s, polyval([1 2 5], s), 'LineWidth', 2);
plot([-4 2], [0 0], 'k:');
ylim([-1.5 8]); grid on; xlabel('s'); ylabel('p(s)');
legend('s^2+3s+2', 's^2+2s+1', 's^2+2s+5');
title('Donde la curva cruza el eje estan las raices reales');
