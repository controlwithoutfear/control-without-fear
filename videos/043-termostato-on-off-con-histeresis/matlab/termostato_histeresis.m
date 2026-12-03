%% Video #43 - Termostato On/Off con histeresis (Control Without Fear)
% Objetivo: simular un cuarto de primer orden controlado con On/Off con histeresis,
%           medir periodo y ciclo de trabajo, y ver el efecto del ancho de banda y del ruido.
% Requisitos: MATLAB base (no requiere toolboxes).
% Como ejecutar: abrir el archivo y presionar Run.
% Errores posibles: ninguno esperado; si cambias K o los umbrales, revisa que (T_ext + K) > consigna + H
%                   (si no, el calefactor no alcanza y la temperatura nunca llega a la banda).
% Resultado esperado (consola): periodo ~503 s y ciclo ~59 % con exterior 10 C; ~977 s y ~85 % con exterior 5 C
clear; clc; close all

%% Parametros
tau = 1200;  K = 20;  S = 22;  H = 1;     % [s], [C], consigna [C], media banda [C]
dt = 1;                                    % paso [s]
T0 = 18;                                   % temperatura inicial [C]
horas = 3;
Text_fn = @(t) 10*(t < 5400) + 5*(t >= 5400);   % exterior: 10 C y a la hora y media baja a 5 C

%% Simulacion
[t, T, u, sw] = simular(T0, horas, Text_fn, H, 0, dt, tau, K, S);

%% Resultados: formulas analiticas vs simulacion
for fase = 1:2
    Text = [10 5]; Text = Text(fase);
    t_on  = tau*log((Text+K-(S-H))/(Text+K-(S+H)));
    t_off = tau*log(((S+H)-Text)/((S-H)-Text));
    fprintf('Exterior %2d C: formula -> periodo %.0f s, ciclo %.1f %%\n', Text, t_on+t_off, 100*t_on/(t_on+t_off));
end
idx1 = t >= 1800 & t < 5400;  idx2 = t >= 7200 & t < 10800;
for k = 1:2
    if k == 1, idx = idx1; else, idx = idx2; end
    uu = u(idx); tt = t(idx);
    subida = find(diff(uu) == 1) + 1;
    fprintf('Simulacion fase %d: periodo %.0f s, ciclo %.1f %%\n', k, mean(diff(tt(subida))), 100*mean(uu));
end
fprintf('Conmutaciones totales: %d\n', sw);

%% Grafica principal
figure('Color','w');
subplot(3,1,1:2); hold on; grid on
plot(t/3600, T, 'Color', [0.18 0.7 0.48], 'LineWidth', 1.8);
yline(S, '--', 'Consigna'); yline(S+H, ':r', 'Apagar'); yline(S-H, ':b', 'Encender');
xline(1.5, ':', 'exterior 10 a 5 C'); ylabel('Temperatura (C)'); title('Termostato On/Off con histeresis');
subplot(3,1,3); area(t/3600, u, 'FaceColor', [0.9 0.28 0.3]); ylim([0 1.2]); grid on
xlabel('Tiempo (horas)'); ylabel('Calefactor');

%% Efecto de la histeresis H
fprintf('\nEfecto de H (exterior 10 C):\n');
for Hh = [0.25 0.5 1 2]
    [tt, TT, uu, ~] = simular(S, 3, @(x) 10, Hh, 0, dt, tau, K, S);
    idx = tt >= 1800; sub = find(diff(uu(idx)) == 1) + 1; t2 = tt(idx);
    per = mean(diff(t2(sub)));
    fprintf('  H = %.2f: periodo %.0f s, %.1f ciclos/h, oscilacion %.2f C\n', Hh, per, 3600/per, max(TT(idx))-min(TT(idx)));
end

%% Ruido del sensor: H = 0 contra H = 1 (los numeros exactos varian con la semilla)
[~, ~, ~, sw0] = simular(S, 1, @(x) 10, 0, 0.15, dt, tau, K, S, 3);
[~, ~, ~, sw1] = simular(S, 1, @(x) 10, 1, 0.15, dt, tau, K, S, 3);
fprintf('\nCon ruido de 0.15 C en 1 h: H = 0 -> %d conmutaciones; H = 1 -> %d conmutaciones\n', sw0, sw1);

%% Funcion local: simulacion del cuarto con termostato
function [t, T, u, sw] = simular(T0, horas, Text_fn, H, ruido, dt, tau, K, S, semilla)
    if nargin >= 10, rng(semilla); end
    n = round(horas*3600/dt);
    t = (0:n)'*dt; T = zeros(n+1,1); u = zeros(n+1,1); T(1) = T0;
    estado = 0; sw = 0; a = exp(-dt/tau);
    for k = 1:n
        medida = T(k) + ruido*randn;
        nuevo = estado;
        if medida < S-H, nuevo = 1; elseif medida > S+H, nuevo = 0; end
        if nuevo ~= estado, sw = sw + 1; end
        estado = nuevo; u(k) = estado;
        Teq = Text_fn((k-1)*dt) + K*estado;
        T(k+1) = Teq + (T(k)-Teq)*a;          % solucion exacta de primer orden en cada paso
    end
    u(n+1) = u(n);
end
