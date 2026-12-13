%% Video #3 - Numeros complejos para control (Control Without Fear)
% Objetivo: operar con numeros complejos en forma rectangular y polar, y comprobar cada numero del video.
% Requisitos: solo MATLAB base (sin toolboxes). Tambien corre en GNU Octave.
% Como ejecutar: guardar como complejos_polar.m y presionar Run.
% Errores posibles: si usaste una variable llamada i o j antes, MATLAB ya no la reconoce como unidad
%                   imaginaria; ejecuta "clear" o escribe 1j en lugar de j.
% Resultado esperado: |z1| = 5, angulo 53.1301 ; z1*z2 = 7+1j ; z1/z2 = -0.5+3.5j ;
%                     e^(j*pi) = -1 ; raices de s^2+2s+5 = -1 +/- 2j
clear; clc; close all
rad2d = @(x) x*180/pi;

%% 1. Forma rectangular y polar
z1 = 3 + 4j;   z2 = 1 - 1j;
fprintf('|z1| = %.4f   angulo = %.4f grados\n', abs(z1), rad2d(angle(z1)));
fprintf('|z2| = %.4f   angulo = %.4f grados\n', abs(z2), rad2d(angle(z2)));
disp('z1 + z2 ='); disp(z1 + z2)
disp('z1 - z2 ='); disp(z1 - z2)
fprintf('z1*conj(z1) = %.1f   (|z1|^2 = %.1f)\n', real(z1*conj(z1)), abs(z1)^2);

p = z1*z2;   q = z1/z2;
fprintf('z1*z2 = %s   |.| = %.4f   angulo = %.4f\n', num2str(p), abs(p), rad2d(angle(p)));
fprintf('|z1|*|z2| = %.4f   angulo1 + angulo2 = %.4f\n', abs(z1)*abs(z2), rad2d(angle(z1)) + rad2d(angle(z2)));
fprintf('z1/z2 = %s   |.| = %.4f   angulo = %.4f\n', num2str(q), abs(q), rad2d(angle(q)));

%% 2. Polar a rectangular y cuidado con el cuadrante
r = 2;  th = 30*pi/180;
z = r*(cos(th) + 1j*sin(th));         % 2 angulo 30 grados
fprintf('2 angulo 30 grados = %.4f + %.4fj\n', real(z), imag(z));
zq = -1 + 1j;
fprintf('atan(b/a) = %.1f (MAL)   atan2(b,a) = %.1f (BIEN)\n', rad2d(atan(imag(zq)/real(zq))), rad2d(atan2(imag(zq), real(zq))));

%% 3. Euler: e^(j*theta) = cos(theta) + j*sin(theta)
for thd = [0 45 90 180]
    e = exp(1j*thd*pi/180);
    fprintf('e^(j*%3d grados) = %.4f %+.4fj\n', thd, real(e), imag(e));
end

%% 4. Raices complejas
disp('raices de s^2+2s+5 :'); disp(roots([1 2 5]).')
disp('raices de s^3+3s^2+7s+5 :'); disp(roots([1 3 7 5]).')
t1 = 1;  e1 = exp((-1+2j)*t1);
fprintf('e^((-1+2j)t) en t=1 : %.4f %+.4fj\n', real(e1), imag(e1));
fprintf('envolvente e^-t en t = pi : %.4f\n', exp(-pi));

%% 5. 1/(1 + j w): magnitud y angulo
for w = [0.1 1 10]
    g = 1/(1 + 1j*w);
    fprintf('w = %4.1f   |g| = %.4f   angulo = %7.2f grados\n', w, abs(g), rad2d(angle(g)));
end

%% 6. Graficas
figure('Color','w');
subplot(1,2,1);
quiver(0,0,real(z1),imag(z1),0,'b','LineWidth',2); hold on
quiver(0,0,real(z2),imag(z2),0,'Color',[0.96 0.65 0.14],'LineWidth',2);
quiver(0,0,real(p),imag(p),0,'Color',[0.18 0.7 0.48],'LineWidth',2);
axis equal; grid on; xlabel('parte real'); ylabel('parte imaginaria');
legend('z1','z2','z1*z2'); title('Plano complejo');
subplot(1,2,2);
t = linspace(0, 6, 1201);
plot(t, exp(-t).*cos(2*t), 'b', 'LineWidth', 2); hold on
plot(t, exp(-t), 'k--'); plot(t, -exp(-t), 'k--');
grid on; xlabel('t (s)'); title('Raices -1 +/- 2j: oscilacion que se apaga');
