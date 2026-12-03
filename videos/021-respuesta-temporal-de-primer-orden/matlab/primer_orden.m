%% Video #21 - Respuesta temporal de primer orden (Control Without Fear)
% Objetivo: comprobar el 63.2 %, el tiempo de asentamiento y la identificacion de K y tau.
% Requisitos: MATLAB y Control System Toolbox (tf, step, stepinfo). El archivo
%             datos_calentador.csv debe estar en la misma carpeta (viene en esta misma carpeta matlab/ del repositorio).
% Como ejecutar: abrir el archivo y presionar Run.
% Errores posibles: "Unrecognized function tf" = falta Control System Toolbox;
%                   "Unable to find file datos_calentador.csv" = copia el CSV junto al script.
% Resultado esperado (consola): 63.21 %, rise 21.97 s, settling 39.12 s; tau por 63.2 % = 39.9 s; tau por log = 37.5 s
clear; clc; close all
BG=[0.043 0.122 0.227]; AZ=[0.184 0.502 0.929]; AM=[0.961 0.651 0.137]; VE=[0.18 0.71 0.48];

%% 1. Porcentajes clave (K = 1, tau = 10 s)
K = 1; tau = 10;
G = tf(K, [tau 1]);
n = [0.5 1 2 3 4 5];
pct = 100*(1 - exp(-n));
fprintf('\nPorcentaje de la respuesta:\n');
for i = 1:numel(n), fprintf('  t = %.1f tau -> %.2f %%\n', n(i), pct(i)); end

%% 2. Tiempos de subida y asentamiento
info = stepinfo(G);                       % subida 10-90 % y asentamiento al 2 %
fprintf('\nstepinfo: RiseTime = %.3f s (2.197 tau), SettlingTime = %.3f s (3.912 tau)\n', info.RiseTime, info.SettlingTime);
fprintf('Polo: s = %.3f  (-1/tau = %.3f)\n', pole(G), -1/tau);

figure('Color','w');
step(G, 0:0.01:55); hold on; grid on
plot(tau, K*(1-exp(-1)), 'o', 'MarkerFaceColor', AM, 'MarkerEdgeColor', AM, 'MarkerSize', 9);
yline(K*(1-exp(-1)), ':'); xline(tau, ':');
title('Respuesta al escalon: en t = tau la salida llega al 63.2 %');

%% 3. Efecto de K y de tau
figure('Color','w');
subplot(1,2,1); hold on; grid on
for tv = [5 10 20], step(tf(1,[tv 1]), 0:0.05:60); end
legend('tau = 5 s','tau = 10 s','tau = 20 s','Location','southeast'); title('Cambia tau: cambia la rapidez');
subplot(1,2,2); hold on; grid on
for kv = [0.5 1 2], step(tf(kv,[10 1]), 0:0.05:60); end
legend('K = 0.5','K = 1','K = 2','Location','southeast'); title('Cambia K: cambia el valor final');

%% 4. Ejemplos del video
Rr = 10e3; Cc = 100e-6; V = 5; tau_rc = Rr*Cc;
fprintf('\nRC: tau = %.2f s; v(1 s) = %.2f V; v(3 s) = %.2f V\n', tau_rc, V*(1-exp(-1)), V*(1-exp(-3)));
y0 = 20; dY = 30; u = 60; tau_h = 40;
fprintf('Calentador: K = %.2f C/%%; T(40 s) = %.2f C; T(100 s) = %.2f C\n', dY/u, y0+dY*(1-exp(-1)), y0+dY*(1-exp(-100/tau_h)));
A = 2; R = 30; q = 0.01;
fprintf('Tanque: tau = %.0f s; h_final = %.2f m; h(180 s) = %.3f m\n', A*R, R*q, R*q*(1-exp(-180/(A*R))));

%% 5. Identificar K y tau desde datos con ruido
d = readmatrix('datos_calentador.csv');   % columnas: t [s], T [C]
ts = d(:,1); ym = d(:,2);
y_final = mean(ym(ts >= 200));
Dy = y_final - y0;  K_est = Dy/u;
nivel = y0 + 0.632*Dy;
i = find(ym >= nivel, 1);
tau63 = interp1([ym(i-1) ym(i)], [ts(i-1) ts(i)], nivel);     % metodo del 63.2 %
mask = ts > 0 & ts <= 100;
p = polyfit(ts(mask), log(1 - (ym(mask)-y0)/Dy), 1);          % metodo de regresion logaritmica
tau_log = -1/p(1);
fprintf('\nK estimada = %.3f C/%% ; tau (63.2 %%) = %.1f s ; tau (log) = %.1f s ; verdadero tau = 40 s\n', K_est, tau63, tau_log);

figure('Color','w');
plot(ts, ym, 'ko'); hold on; grid on
tf_ = 0:0.5:250; plot(tf_, y0 + Dy*(1-exp(-tf_/tau63)), 'Color', VE, 'LineWidth', 2);
plot(tau63, nivel, 'o', 'MarkerFaceColor', AM, 'MarkerEdgeColor', AM, 'MarkerSize', 9);
xlabel('Tiempo (s)'); ylabel('Temperatura (C)'); legend('Datos','Ajuste','63.2 %','Location','southeast');
title('Identificacion de K y tau');
