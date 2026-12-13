%% Video #4 - Ecuaciones diferenciales explicadas facil (Control Without Fear)
% Objetivo: resolver numericamente tres ecuaciones diferenciales (taza que se enfria, masa-resorte-amortiguador
%           y tanque no lineal) y comparar con la formula exacta y con el metodo de Euler.
% Requisitos: solo MATLAB base (ode45 viene incluido; no hace falta ninguna toolbox). Tambien corre en GNU Octave.
% Como ejecutar: guardar como ecuaciones_diferenciales.m y presionar Run.
% Errores posibles: si ode45 avisa "step size too small" en el tanque, revisa que h no sea negativo
%                   (usamos max(h,0) dentro de la raiz).
% Resultado esperado: T(600 s) = 45.7516 ; Euler dt=60 -> 22.9674 ; pico del resorte 0.4183 m en 1.58 s ;
%                     tanque h(inf) = 4 m (q_in = 0.1) y 16 m (q_in = 0.2)
clear; clc; close all

%% 1. Taza de cafe: dT/dt = -(T - Tamb)/tau
T0 = 90;  Tamb = 20;  tau = 600;
f  = @(t, T) -(T - Tamb)/tau;
Texacta = @(t) Tamb + (T0 - Tamb)*exp(-t/tau);       % solucion que probamos a mano
fprintf('Pendiente inicial = %.4f C/s = %.1f C por minuto\n', -(T0-Tamb)/tau, -(T0-Tamb)/tau*60);
fprintf('T(600 s) exacta = %.4f C ; T(1800 s) exacta = %.4f C\n', Texacta(600), Texacta(1800));

[tr, Tr] = ode45(f, [0 3600], T0, odeset('RelTol',1e-10,'AbsTol',1e-10));
fprintf('ode45 contra formula, error maximo = %.2e C\n', max(abs(Tr - Texacta(tr))));

% Metodo de Euler: T(k+1) = T(k) + dt*f(T(k))
fprintf('   dt (s)   T_euler(1800 s)   error\n');
for dt = [300 60 10 1]
    n = round(3600/dt);  T = zeros(n+1,1);  T(1) = T0;
    for k = 1:n
        T(k+1) = T(k) + dt*f((k-1)*dt, T(k));
    end
    v = T(round(1800/dt)+1);
    fprintf('%7d   %14.4f   %.4f\n', dt, v, abs(v - Texacta(1800)));
end

%% 2. Cuarto con calefactor: tau*dy/dt + y = K*u   (y = T - Tamb)
K = 0.2;  tau_c = 100;  u = 50;
yc = @(t) K*u*(1 - exp(-t/tau_c));
fprintf('y(100) = %.4f ; y(300) = %.4f ; y(inf) = %.1f C  -> T final = %.1f C\n', yc(100), yc(300), K*u, 20 + K*u);

%% 3. Masa-resorte-amortiguador: m x'' + c x' + k x = F   (dos estados: x y v = x')
m = 1;  c = 0.5;  k = 4;  F = 1;
r = roots([m c k]);                                   % probar x = e^(s t)
fprintf('raices de m s^2 + c s + k : %.4f %+.4fj\n', real(r(1)), imag(r(1)));
fprintf('periodo de oscilacion = %.4f s\n', 2*pi/abs(imag(r(1))));
fm = @(t, y) [y(2); (F - c*y(2) - k*y(1))/m];
opts = odeset('RelTol',1e-9,'AbsTol',1e-11,'MaxStep',0.01);
[tm, ym] = ode45(fm, [0 30], [0; 0], opts);
[pico, ip] = max(ym(:,1));
fprintf('F = 1 N: valor final F/k = %.4f ; x(30) = %.4f ; pico = %.4f m en t = %.2f s\n', F/k, ym(end,1), pico, tm(ip));

%% 4. Tanque no lineal: A dh/dt = q_in - kk*sqrt(h)
A = 2;  kk = 0.05;
for qin = [0.1 0.2]
    ft = @(t, h) (qin - kk*sqrt(max(h,0)))/A;
    [tt, hh] = ode45(ft, [0 4000], 0, odeset('RelTol',1e-9,'AbsTol',1e-12));
    fprintf('q_in = %.1f : h(inf) = %.1f m ; h(4000 s) simulado = %.4f m\n', qin, (qin/kk)^2, hh(end));
end

%% 5. Graficas
figure('Color','w');
subplot(1,3,1);
plot(tr/60, Tr, 'b', 'LineWidth', 2); grid on; xlabel('min'); ylabel('T (C)'); title('Taza');
subplot(1,3,2);
plot(tm, ym(:,1), 'b', 'LineWidth', 2); hold on; plot([0 30], [F/k F/k], 'k--'); grid on;
xlabel('s'); ylabel('x (m)'); title('Masa-resorte');
subplot(1,3,3);
ft = @(t, h) (0.1 - kk*sqrt(max(h,0)))/A;
[tt, hh] = ode45(ft, [0 4000], 0);
plot(tt, hh, 'b', 'LineWidth', 2); grid on; xlabel('s'); ylabel('h (m)'); title('Tanque');
