%% ================================================================
%% PROIECT PASC - Motor de Curent Continuu
%% Script complet: stare, FT, raspuns OL, proiectare reactie stare
%% ================================================================
clear; clc; close all;

fprintf('╔══════════════════════════════════════════════════════╗\n');
fprintf('║        PROIECT PASC - Motor DC - Script Complet      ║\n');
fprintf('╚══════════════════════════════════════════════════════╝\n\n');

%% ================================================================
%% 1. PARAMETRII SISTEMULUI
%% ================================================================
J  = 3.2284e-6;   % moment de inertie [kg*m^2/s^2]
b  = 3.5077e-6;   % amortizare mecanica [Nms]
K  = 0.0274;      % Ke = Kt = K [Nm/A]
R  = 4;           % rezistenta electrica [Ohm]
L  = 2.75e-6;     % inductanta [H]

fprintf('━━━ 1. PARAMETRII SISTEMULUI ━━━━━━━━━━━━━━━━━━━━━━━━\n');
fprintf('  J  = %.4e kg·m²/s²\n', J);
fprintf('  b  = %.4e Nms\n', b);
fprintf('  K  = Ke = Kt = %.4f Nm/A\n', K);
fprintf('  R  = %.1f Ω\n', R);
fprintf('  L  = %.2e H\n\n', L);

%% ================================================================
%% 2. REPREZENTAREA DE STARE
%%    x1=theta, x2=dtheta/dt, x3=i
%%    dx1 = x2
%%    dx2 = -(b/J)*x2 + (K/J)*x3
%%    dx3 = -(K/L)*x2 - (R/L)*x3 + (1/L)*u
%% ================================================================
fprintf('━━━ 2. REPREZENTAREA DE STARE ━━━━━━━━━━━━━━━━━━━━━━━\n');

A = [0,    1,      0;
     0,   -b/J,   K/J;
     0,   -K/L,  -R/L];

B = [0; 0; 1/L];
C = [1, 0, 0];
D = 0;

fprintf('Matricea A:\n');
disp(A);
fprintf('Vectorul B (transpus pentru afisare):\n');
disp(B');
fprintf('Vectorul C:\n');
disp(C);

sys_ss = ss(A, B, C, D);
sys_ss.StateName  = {'theta'; 'dtheta_dt'; 'i'};
sys_ss.InputName  = {'V'};
sys_ss.OutputName = {'theta'};

% Polii in circuit deschis
p_ol = eig(A);
fprintf('Polii in circuit DESCHIS (eig(A)):\n');
for k=1:length(p_ol)
    if imag(p_ol(k))~=0
        fprintf('  p%d = %.4f + %.4fi\n', k, real(p_ol(k)), imag(p_ol(k)));
    else
        fprintf('  p%d = %.4f\n', k, real(p_ol(k)));
    end
end

% Verificare controlabilitate si observabilitate
Co = ctrb(A, B);
Ob = obsv(A, C);
fprintf('\nRang matrice controlabilitate: %d/%d → %s\n', ...
    rank(Co), size(A,1), iff(rank(Co)==size(A,1),'CONTROLABIL','NECONTROLABIL'));
fprintf('Rang matrice observabilitate:  %d/%d → %s\n\n', ...
    rank(Ob), size(A,1), iff(rank(Ob)==size(A,1),'OBSERVABIL','NEOBSERVABIL'));

%% ================================================================
%% 3. FUNCTIA DE TRANSFER
%%    G(s) = K / [s*(J*L*s^2 + (J*R+b*L)*s + (b*R+K^2))]
%% ================================================================
fprintf('━━━ 3. FUNCTIA DE TRANSFER G(s) ━━━━━━━━━━━━━━━━━━━━━\n');

num_tf = K;
den_tf = [J*L,  J*R + b*L,  b*R + K^2,  0];

sys_tf = tf(num_tf, den_tf);
fprintf('G(s) = Kt / [s*(J*L*s² + (J*R+b*L)*s + (b*R+Kt*Ke))]\n\n');
fprintf('Numeric: G(s) =\n');
disp(sys_tf);

% Polii si zerourile FT
[z_tf, p_tf, ~] = zpkdata(sys_tf, 'v');
fprintf('Poli FT: '); fprintf('%.3f  ', p_tf); fprintf('\n');
fprintf('Zerouri FT: %s\n\n', iff(isempty(z_tf),'niciun zero',''));

%% ================================================================
%% 4. RASPUNSUL IN CIRCUIT DESCHIS (cerinta b)
%% ================================================================
fprintf('━━━ 4. RASPUNS CIRCUIT DESCHIS (cerinta b) ━━━━━━━━━━━\n');
fprintf('Pol la s=0 → sistem integrator → rampa la treapta unitate\n\n');

t_ol = linspace(0, 0.2, 4000);
[y_ol, t_ol] = step(sys_tf, t_ol);

fig1 = figure('Name','(b) Circuit Deschis','NumberTitle','off','Position',[50 500 700 420]);
plot(t_ol, y_ol, 'b-', 'LineWidth', 2.5);
xlabel('Timp [s]', 'FontSize', 12);
ylabel('\theta(t) [rad]', 'FontSize', 12);
title('Raspuns circuit deschis la treapta unitara', 'FontSize', 13, 'FontWeight', 'bold');
grid on; box on;
annotation('textbox',[0.55 0.15 0.35 0.12],'String', ...
    {'Sistem de tip 1 (integrator)','Raspuns = rampa divergenta','Necesita control in BCI'}, ...
    'FitBoxToText','on','BackgroundColor',[0.95 0.95 1],'EdgeColor',[0.4 0.4 0.8]);

%% ================================================================
%% 5. PROIECTAREA REACTIEI DUPA STARE (cerinta c)
%% ================================================================
fprintf('━━━ 5. PROIECTARE REACTIE DUPA STARE (cerinta c) ━━━━━\n');

%% --- Specificatii ---
OS_max = 0.16;   % suprareglaj maxim 16%
tr_max = 0.04;   % timp de reglare maxim [s]

%% --- Calculul parametrilor polilor dominanti ---
% Din OS: zeta >= -ln(OS)/sqrt(pi^2+ln(OS)^2)
zeta_min = -log(OS_max) / sqrt(pi^2 + log(OS_max)^2);
% Din tr: wn >= 4/(zeta*tr)  (criteriul 2%)
zeta = 0.6;
wn   = max(4/(zeta*tr_max), 300);   % alegem cel putin 300 rad/s

fprintf('Specificatii:\n');
fprintf('  OS < %.0f%%  →  zeta_min = %.4f  →  ales zeta = %.2f\n', OS_max*100, zeta_min, zeta);
fprintf('  tr < %.3f s  →  wn_min = %.1f rad/s  →  ales wn = %.1f rad/s\n\n', tr_max, 4/(zeta*tr_max), wn);

%% --- Polii doriti ---
sigma = zeta * wn;
wd    = wn * sqrt(1 - zeta^2);
p1    = -sigma + 1j*wd;
p2    = -sigma - 1j*wd;
p3    = -10 * sigma;   % pol real departe (neglijabil)

poli_doriti = [p1, p2, p3];

fprintf('Polii doriti:\n');
fprintf('  p1 = %.2f + %.2fi  (dominant)\n', real(p1), imag(p1));
fprintf('  p2 = %.2f - %.2fi  (dominant)\n', real(p1), imag(p1));
fprintf('  p3 = %.2f           (departe, neglijabil)\n\n', real(p3));

%% --- Gain K prin metoda place ---
K_fb = place(A, B, poli_doriti);
fprintf('Gainul K = [K1, K2, K3] calculat cu place():\n');
fprintf('  K1 = %.6f\n', K_fb(1));
fprintf('  K2 = %.6f\n', K_fb(2));
fprintf('  K3 = %.6f\n\n', K_fb(3));

%% --- Verificare poli BCI ---
A_cl = A - B * K_fb;
p_cl = eig(A_cl);
fprintf('Polii in bucla INCHISA (eig(A-B*K)):\n');
for k=1:length(p_cl)
    if abs(imag(p_cl(k)))>1e-6
        fprintf('  p%d = %.2f + %.2fi\n', k, real(p_cl(k)), imag(p_cl(k)));
    else
        fprintf('  p%d = %.2f\n', k, real(p_cl(k)));
    end
end
fprintf('\n');

%% --- Precompensatorul Nr ---
Nr = 1 / (C * (-(A - B*K_fb) \ B));
fprintf('Precompensatorul Nr = %.6f\n\n', Nr);

%% --- Sistem BCI ---
sys_cl = ss(A_cl, B*Nr, C, D);

%% ================================================================
%% 6. SIMULARE SI GRAFICE COMPLETE
%% ================================================================
fprintf('━━━ 6. SIMULARE SI PERFORMANTE ━━━━━━━━━━━━━━━━━━━━━━━\n');

t_cl = linspace(0, 0.12, 8000);
[y_cl, t_cl] = step(sys_cl, t_cl);

% Performante
info = stepinfo(y_cl, t_cl);
ess  = abs(1 - y_cl(end));

fprintf('Rezultate:\n');
fprintf('  Timp de crestere (10%%→90%%):   %.4f s\n', info.RiseTime);
fprintf('  Timp de reglare  (±2%%):        %.4f s\n', info.SettlingTime);
fprintf('  Suprareglaj:                   %.2f%%\n', info.Overshoot);
fprintf('  Valoare stationara:            %.6f\n', y_cl(end));
fprintf('  Eroare stationara:             %.2e\n\n', ess);

fprintf('Verificare cerinte:\n');
chk = @(v,s) fprintf('  %-35s %s\n', s, iff(v,'[OK]','[FAIL]'));
chk(info.SettlingTime < tr_max,  sprintf('tr = %.4f s < %.3f s?', info.SettlingTime, tr_max));
chk(info.Overshoot    < 16,      sprintf('OS = %.2f%% < 16%%?', info.Overshoot));
chk(ess < 0.01,                  sprintf('Eroare stationara = %.2e < 0.01?', ess));
fprintf('\n');

%% --- Figura 2: Raspuns BCI ---
fig2 = figure('Name','(c) Reactie dupa stare','NumberTitle','off','Position',[760 500 700 420]);
plot(t_cl, y_cl, 'r-', 'LineWidth', 2.5); hold on;
yline(1,       'k--', 'Referinta', 'LineWidth', 1.2, 'LabelHorizontalAlignment','left');
yline(1.16,    'g--', 'OS=16%',    'LineWidth', 1,   'LabelHorizontalAlignment','right');
yline(0.98,    'm:',  '±2%',       'LineWidth', 1);
yline(1.02,    'm:',  '',          'LineWidth', 1);
xline(tr_max,  'b--', 'tr=0.04s', 'LineWidth', 1.2, 'LabelVerticalAlignment','bottom');
if info.SettlingTime > 0
    xline(info.SettlingTime, 'r:', sprintf('ts=%.3fs',info.SettlingTime), 'LineWidth',1);
end
xlabel('Timp [s]', 'FontSize', 12);
ylabel('\theta(t) [rad]', 'FontSize', 12);
title('Raspuns bucla inchisa - Reactie dupa stare + precompensator Nr', 'FontSize',13,'FontWeight','bold');
legend('y(t) - BCI', 'Location','southeast');
ylim([-0.05, 1.35]); xlim([0, 0.1]);
grid on; box on;

%% --- Figura 3: Loc de radacini ---
fig3 = figure('Name','Loc de radacini','NumberTitle','off','Position',[50 30 700 420]);
rlocus(sys_tf);
hold on;
plot(real(poli_doriti), imag(poli_doriti), 'rx', 'MarkerSize', 16, 'LineWidth', 3);
% Linii de ghidaj zeta si wn
theta_z = acos(zeta);
r_max   = wn * 2.5;
plot([0, -r_max*cos(theta_z)], [0, r_max*sin(theta_z)],  'g--', 'LineWidth', 1);
plot([0, -r_max*cos(theta_z)], [0, -r_max*sin(theta_z)], 'g--', 'LineWidth', 1);
viscircles([0,0], wn, 'Color',[0.2 0.6 0.2], 'LineStyle','--', 'LineWidth',1);
title('Locul radacinilor + polii doriti', 'FontSize',13,'FontWeight','bold');
legend({'Loc radacini','Poli doriti (×)','Linie zeta=0.6','Cerc wn=300'}, ...
       'Location','southwest','FontSize',9);
xlim([-2500, 500]); grid on;

%% --- Figura 4: Diagrama Bode OL ---
fig4 = figure('Name','Diagrama Bode OL','NumberTitle','off','Position',[760 30 700 420]);
margin(sys_tf);
title('Diagrama Bode - Circuit deschis', 'FontSize',13,'FontWeight','bold');
grid on;

%% --- Figura 5: Starile sistemului ---
fig5 = figure('Name','Evolutia starilor','NumberTitle','off','Position',[50 30 1100 320]);
[Y5, T5, X5] = step(sys_cl, t_cl);
subplot(1,3,1);
plot(T5, X5(:,1), 'r-', 'LineWidth',2); grid on;
xlabel('t [s]'); ylabel('\theta [rad]');
title('x_1 = \theta (pozitie)'); yline(1,'k--');

subplot(1,3,2);
plot(T5, X5(:,2), 'b-', 'LineWidth',2); grid on;
xlabel('t [s]'); ylabel('\theta'' [rad/s]');
title('x_2 = \theta'' (viteza)'); yline(0,'k--');

subplot(1,3,3);
plot(T5, X5(:,3), 'g-', 'LineWidth',2); grid on;
xlabel('t [s]'); ylabel('i [A]');
title('x_3 = i (curent)'); yline(0,'k--');
sgtitle('Evolutia starilor sistemului in bucla inchisa', 'FontSize',12,'FontWeight','bold');

fprintf('Script terminat. %d figuri generate.\n', 5);
fprintf('Salveaza parametrii pentru aplicatia Python:\n');
fprintf('  zeta=%.2f, wn=%.1f, K1=%.4f, K2=%.4f, K3=%.6f, Nr=%.4f\n', ...
        zeta, wn, K_fb(1), K_fb(2), K_fb(3), Nr);

%% ================================================================
%% FUNCTII AJUTATOARE
%% ================================================================
function s = iff(cond, a, b)
    if cond; s = a; else; s = b; end
end

function chk = check(val, label)
    if val; tag = '[OK]'; else; tag = '[FAIL]'; end
    fprintf('  %-38s %s\n', label, tag);
end