%% Video #1 - Lazo abierto vs lazo cerrado (Control Without Fear)
% Objetivo: comparar un lazo abierto y un lazo cerrado con control proporcional
%           en una planta de primer orden con error de modelo y una perturbacion.
% Requisitos: MATLAB y Control System Toolbox (tf, feedback, lsim). No requiere Simulink.
% Como ejecutar: guardar como lazo_abierto_vs_cerrado.m y presionar Run.
% Errores posibles: si "tf" no se reconoce, falta Control System Toolbox
%                   (alternativa: usar el modelo de Simulink de simulink_instrucciones.md).
% Resultado esperado: lazo abierto 0.80 -> 0.64 ; lazo cerrado 0.889 -> 0.871
clear; clc; close all

%% Parametros
K_nom  = 1.0;     % ganancia que el disenador supone
K_real = 0.8;     % ganancia real de la planta
tau    = 10;      % constante de tiempo [s]
r      = 1;       % referencia
d_val  = -0.2;    % perturbacion en la entrada de la planta
t_d    = 60;      % instante de la perturbacion [s]
Kp     = 10;      % ganancia proporcional del lazo cerrado

t = linspace(0, 120, 6001)';
d = d_val * (t >= t_d);        % escalon de perturbacion
ru = r * ones(size(t));

%% Planta real
G = tf(K_real, [tau 1]);

%% Lazo abierto: u = r / K_nom, sin sensor
u_ol = ru / K_nom;
y_ol = lsim(G, u_ol + d, t);

%% Lazo cerrado con control proporcional u = Kp (r - y)
T_r = feedback(Kp*G, 1);       % de r a y
T_d = feedback(G, Kp);         % de d a y
y_cl = lsim(T_r, ru, t) + lsim(T_d, d, t);
u_cl = Kp * (ru - y_cl);

%% Resultados numericos
idx = @(tt) find(t >= tt, 1);
fprintf('Lazo abierto : antes %.4f  despues %.4f\n', y_ol(idx(59)), y_ol(idx(119)));
fprintf('Lazo cerrado : antes %.4f  despues %.4f\n', y_cl(idx(59)), y_cl(idx(119)));
fprintf('Constante de tiempo en lazo cerrado: %.3f s\n', tau/(1+Kp*K_real));

%% Graficas
figure('Color','w');
plot(t, y_ol, 'r', 'LineWidth', 2); hold on
plot(t, y_cl, 'Color', [0.18 0.7 0.48], 'LineWidth', 2)
yline(r, '--', 'Referencia', 'Color', [0.96 0.65 0.14], 'LineWidth', 1.5);
xline(t_d, ':', 'Perturbacion');
grid on; xlabel('Tiempo (s)'); ylabel('Salida y(t)');
legend('Lazo abierto', 'Lazo cerrado (Kp = 10)', 'Location', 'southeast');
title('Lazo abierto vs lazo cerrado');

figure('Color','w');
plot(t, u_ol, 'r', 'LineWidth', 2); hold on
plot(t, u_cl, 'Color', [0.18 0.7 0.48], 'LineWidth', 2)
xlim([0 30]); grid on; xlabel('Tiempo (s)'); ylabel('Senal de control u(t)');
legend('u en lazo abierto', 'u en lazo cerrado');
