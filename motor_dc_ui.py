"""
PASC - Motor DC: Aplicatie interactiva Python
Interfata grafica cu PyQt5 + matplotlib
Permite modificarea parametrilor in timp real
"""

import sys
import numpy as np
from scipy import signal
from scipy.linalg import eigvals, solve

# ── GUI ──────────────────────────────────────────────────────────
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QGroupBox, QLabel, QSlider, QDoubleSpinBox,
    QPushButton, QTabWidget, QSplitter, QFrame, QComboBox,
    QCheckBox, QTextEdit, QSizePolicy
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor, QPalette

# ── Matplotlib in Qt ─────────────────────────────────────────────
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavToolbar
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
plt.style.use('seaborn-v0_8-whitegrid')

# ═══════════════════════════════════════════════════════════════════
# NUCLEUL DE CALCUL - independent de GUI
# ═══════════════════════════════════════════════════════════════════
class MotorDC:
    def __init__(self):
        # Parametrii fizici impliciți
        self.J = 3.2284e-6
        self.b = 3.5077e-6
        self.K = 0.0274
        self.R = 4.0
        self.L = 2.75e-6
        # Parametrii controler impliciți
        self.zeta = 0.6
        self.wn   = 300.0
        self._build()

    def _build(self):
        J, b, K, R, L = self.J, self.b, self.K, self.R, self.L
        # Matricele stare
        self.A = np.array([[0,    1,       0    ],
                           [0,   -b/J,    K/J   ],
                           [0,   -K/L,   -R/L   ]])
        self.B = np.array([[0], [0], [1/L]])
        self.C = np.array([[1, 0, 0]])
        self.D = np.array([[0]])
        # Funcția de transfer
        self.num_tf = [K]
        self.den_tf = [J*L, J*R + b*L, b*R + K**2, 0]
        self.sys_ol = signal.TransferFunction(self.num_tf, self.den_tf)

    def poli_ol(self):
        return np.roots(self.den_tf)

    def _poli_doriti(self):
        σ  = self.zeta * self.wn
        wd = self.wn * np.sqrt(max(1 - self.zeta**2, 0))
        return np.array([-σ + 1j*wd, -σ - 1j*wd, -10*σ])

    def _place(self, poles):
        """Ackermann manual pentru sistem de ordin 3"""
        A, B = self.A, self.B.flatten()
        n = 3
        # Polinom caracteristic dorit
        p = np.poly(poles)  # coeficienti [1, a2, a1, a0]
        # p(A)
        pA = (p[0]*np.linalg.matrix_power(A,3) +
              p[1]*np.linalg.matrix_power(A,2) +
              p[2]*A + p[3]*np.eye(n))
        # Matrice controlabilitate
        Co = np.column_stack([B, A@B, A@A@B])
        e  = np.array([0, 0, 1])
        try:
            K_gain = e @ np.linalg.inv(Co) @ pA
        except np.linalg.LinAlgError:
            K_gain = np.zeros(3)
        return K_gain

    def proiecteaza(self):
        poli = self._poli_doriti()
        self.K_fb = self._place(poli)
        self.A_cl = self.A - self.B @ self.K_fb.reshape(1,-1)
        # Precompensator Nr
        try:
            dc_gain = self.C @ np.linalg.solve(-self.A_cl, self.B)
            self.Nr = 1.0 / float(dc_gain.item())
        except:
            self.Nr = 1.0
        self.poli_cl = eigvals(self.A_cl)
        return self.K_fb, self.Nr, self.poli_cl

    def step_ol(self, t_end=0.3, n=5000):
        t = np.linspace(0, t_end, n)
        _, y = signal.step(self.sys_ol, T=t)
        return t, y

    def step_cl(self, t_end=0.12, n=8000):
        sys_cl = signal.StateSpace(self.A_cl,
                                   self.B * self.Nr,
                                   self.C, self.D)
        t = np.linspace(0, t_end, n)
        t_out, y_out = signal.step(sys_cl, T=t)
        return t_out, y_out.flatten()

    def step_states(self, t_end=0.12, n=8000):
        """Returneaza si evolutia starilor"""
        sys_cl = signal.StateSpace(self.A_cl,
                                   self.B * self.Nr,
                                   np.eye(3), np.zeros((3,1)))
        t = np.linspace(0, t_end, n)
        t_out, y_out = signal.step(sys_cl, T=t)
        return t_out, y_out  # y_out: (n, 3) = [theta, dtheta, i]

    def bode(self):
        w = np.logspace(0, 8, 2000)
        w_out, H = signal.freqs(self.num_tf, self.den_tf, worN=w)
        mag_db = 20*np.log10(np.abs(H) + 1e-300)
        phase  = np.angle(H, deg=True)
        return w_out, mag_db, phase

    def rlocus_approx(self):
        """Calculam cateva puncte din locul radacinilor"""
        K_vals = np.logspace(-3, 6, 800)
        roots_list = []
        for k in K_vals:
            r = np.roots(np.array(self.den_tf) + k * np.array([0,0,0,self.num_tf[0]]))
            roots_list.append(r)
        return K_vals, np.array(roots_list)

    def performante(self, t, y):
        """Calculeaza indicatori de performanta"""
        y_fin = y[-1]
        # Timp de crestere 10-90%
        try:
            i10 = np.where(y >= 0.1*y_fin)[0][0]
            i90 = np.where(y >= 0.9*y_fin)[0][0]
            tr  = t[i90] - t[i10]
        except:
            tr = float('nan')
        # Suprareglaj
        os = max(0, (np.max(y) - y_fin) / y_fin * 100)
        # Timp de reglare (±2%)
        try:
            mask = np.abs(y - y_fin) > 0.02 * abs(y_fin)
            ts   = t[np.where(mask)[0][-1]] if np.any(mask) else 0
        except:
            ts = float('nan')
        return {'tr': tr, 'os': os, 'ts': ts, 'ess': abs(1 - y_fin)}


# ═══════════════════════════════════════════════════════════════════
# CANVAS MATPLOTLIB personalizat
# ═══════════════════════════════════════════════════════════════════
class PlotCanvas(FigureCanvas):
    def __init__(self, fig):
        super().__init__(fig)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)


# ═══════════════════════════════════════════════════════════════════
# FEREASTRA PRINCIPALA
# ═══════════════════════════════════════════════════════════════════
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.motor = MotorDC()
        self.motor.proiecteaza()
        self._init_ui()
        self._update_all()

    # ── Layout principal ─────────────────────────────────────────
    def _init_ui(self):
        self.setWindowTitle("PASC — Motor DC: Proiectare Reactie dupa Stare")
        self.setMinimumSize(1400, 820)

        central = QWidget()
        self.setCentralWidget(central)
        main_h = QHBoxLayout(central)
        main_h.setContentsMargins(6, 6, 6, 6)
        main_h.setSpacing(8)

        # ── Panou stanga: controale ──────────────────────────────
        left = QWidget(); left.setFixedWidth(310)
        left_v = QVBoxLayout(left)
        left_v.setSpacing(8)

        left_v.addWidget(self._grup_fizic())
        left_v.addWidget(self._grup_controler())
        left_v.addWidget(self._grup_rezultate())
        left_v.addWidget(self._grup_butoane())
        left_v.addStretch()

        # ── Panou dreapta: grafice ───────────────────────────────
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)

        self.tab_main   = self._tab_main()
        self.tab_states = self._tab_states()
        self.tab_rlocus = self._tab_rlocus()
        self.tab_bode   = self._tab_bode()

        self.tabs.addTab(self.tab_main,   "Raspunsuri OL / BCI")
        self.tabs.addTab(self.tab_states, "Evolutia starilor")
        self.tabs.addTab(self.tab_rlocus, "Loc de radacini")
        self.tabs.addTab(self.tab_bode,   "Diagrama Bode OL")

        main_h.addWidget(left)
        main_h.addWidget(self.tabs, 1)

    # ── Grup: parametrii fizici ──────────────────────────────────
    def _grup_fizic(self):
        grp = QGroupBox("Parametrii fizici ai motorului")
        grp.setFont(QFont("Arial", 9, QFont.Bold))
        g = QGridLayout(grp)
        g.setVerticalSpacing(4)

        params = [
            ("J  [kg·m²]", "J",  3.2284e-6, 1e-7,  1e-4,  1e-7),
            ("b  [Nms]",   "b",  3.5077e-6, 1e-8,  1e-4,  1e-8),
            ("K=Ke=Kt [Nm/A]","K", 0.0274,  0.001, 0.5,   0.001),
            ("R  [Ω]",     "R",  4.0,       0.1,   20.0,  0.1),
            ("L  [H]",     "L",  2.75e-6,   1e-7,  1e-3,  1e-8),
        ]
        self.spins_fizic = {}
        for row, (lbl, attr, val, mn, mx, step) in enumerate(params):
            g.addWidget(QLabel(lbl), row, 0)
            sp = QDoubleSpinBox()
            sp.setDecimals(9); sp.setRange(mn, mx)
            sp.setSingleStep(step); sp.setValue(val)
            sp.setFixedWidth(130)
            sp.valueChanged.connect(lambda v, a=attr: self._on_fizic(a, v))
            g.addWidget(sp, row, 1)
            self.spins_fizic[attr] = sp
        return grp

    # ── Grup: parametrii controler ───────────────────────────────
    def _grup_controler(self):
        grp = QGroupBox("Parametrii controler (reactie dupa stare)")
        grp.setFont(QFont("Arial", 9, QFont.Bold))
        g = QGridLayout(grp)
        g.setVerticalSpacing(6)

        # zeta
        g.addWidget(QLabel("Amortizare ζ:"), 0, 0)
        self.sl_zeta = self._slider(10, 99, 60)
        self.lbl_zeta = QLabel("0.60")
        self.sl_zeta.valueChanged.connect(self._on_zeta)
        g.addWidget(self.sl_zeta, 0, 1); g.addWidget(self.lbl_zeta, 0, 2)

        # wn
        g.addWidget(QLabel("Pulsatie ωn [rad/s]:"), 1, 0)
        self.sl_wn = self._slider(50, 1500, 300)
        self.lbl_wn = QLabel("300")
        self.sl_wn.valueChanged.connect(self._on_wn)
        g.addWidget(self.sl_wn, 1, 1); g.addWidget(self.lbl_wn, 1, 2)

        # Separator
        line = QFrame(); line.setFrameShape(QFrame.HLine)
        g.addWidget(line, 2, 0, 1, 3)
        g.addWidget(QLabel("Sau modifica K direct:"), 3, 0, 1, 3)

        self.spins_K = {}
        for row, (lbl, attr, val) in enumerate([
            ("K₁ (pozitie):",  "k1", 0.0),
            ("K₂ (viteza):",   "k2", 0.0),
            ("K₃ (curent):",   "k3", 0.0),
        ], start=4):
            g.addWidget(QLabel(lbl), row, 0)
            sp = QDoubleSpinBox()
            sp.setDecimals(4); sp.setRange(-1e8, 1e8)
            sp.setSingleStep(0.01); sp.setValue(val)
            sp.setFixedWidth(110)
            sp.valueChanged.connect(lambda v, a=attr: self._on_K_direct(a, v))
            g.addWidget(sp, row, 1, 1, 2)
            self.spins_K[attr] = sp

        self._k_direct_mode = False
        return grp

    # ── Grup: rezultate ──────────────────────────────────────────
    def _grup_rezultate(self):
        grp = QGroupBox("Performante calculate")
        grp.setFont(QFont("Arial", 9, QFont.Bold))
        g = QGridLayout(grp)
        g.setVerticalSpacing(3)

        labels = ["tr (0→90%) [s]:", "ts (±2%) [s]:",
                  "OS [%]:", "Ess pozitie:", "Nr:"]
        self.lbl_perf = {}
        for i, lbl in enumerate(labels):
            g.addWidget(QLabel(lbl), i, 0)
            v = QLabel("—")
            v.setFont(QFont("Menlo", 10, QFont.Bold))
            v.setAlignment(Qt.AlignRight)
            g.addWidget(v, i, 1)
            self.lbl_perf[lbl] = v

        # Semafoare OK/FAIL
        self.lbl_ok = {}
        for i, lbl in enumerate(["tr < 0.04s:", "OS < 16%:", "Ess = 0:"]):
            g.addWidget(QLabel(lbl), i, 2)
            v = QLabel("—")
            v.setAlignment(Qt.AlignCenter)
            g.addWidget(v, i, 3)
            self.lbl_ok[lbl] = v

        return grp

    # ── Grup: butoane ────────────────────────────────────────────
    def _grup_butoane(self):
        grp = QGroupBox()
        h = QHBoxLayout(grp)
        btn_reset = QPushButton("Reset implicit")
        btn_reset.clicked.connect(self._reset)
        btn_export = QPushButton("Export parametri")
        btn_export.clicked.connect(self._export)
        h.addWidget(btn_reset); h.addWidget(btn_export)
        return grp

    # ── Taburi grafice ───────────────────────────────────────────
    def _tab_main(self):
        w = QWidget()
        v = QVBoxLayout(w)
        self.fig_main = Figure(figsize=(10, 6), tight_layout=True)
        self.ax_ol  = self.fig_main.add_subplot(1, 2, 1)
        self.ax_cl  = self.fig_main.add_subplot(1, 2, 2)
        self.canvas_main = PlotCanvas(self.fig_main)
        v.addWidget(NavToolbar(self.canvas_main, w))
        v.addWidget(self.canvas_main)
        return w

    def _tab_states(self):
        w = QWidget()
        v = QVBoxLayout(w)
        self.fig_states = Figure(figsize=(10, 5), tight_layout=True)
        self.ax_s = [self.fig_states.add_subplot(1,3,i+1) for i in range(3)]
        self.canvas_states = PlotCanvas(self.fig_states)
        v.addWidget(NavToolbar(self.canvas_states, w))
        v.addWidget(self.canvas_states)
        return w

    def _tab_rlocus(self):
        w = QWidget()
        v = QVBoxLayout(w)
        self.fig_rl = Figure(figsize=(10, 6), tight_layout=True)
        self.ax_rl  = self.fig_rl.add_subplot(1,1,1)
        self.canvas_rl = PlotCanvas(self.fig_rl)
        v.addWidget(NavToolbar(self.canvas_rl, w))
        v.addWidget(self.canvas_rl)
        return w

    def _tab_bode(self):
        w = QWidget()
        v = QVBoxLayout(w)
        self.fig_bode = Figure(figsize=(10, 6), tight_layout=True)
        self.ax_bm = self.fig_bode.add_subplot(2,1,1)
        self.ax_bp = self.fig_bode.add_subplot(2,1,2)
        self.canvas_bode = PlotCanvas(self.fig_bode)
        v.addWidget(NavToolbar(self.canvas_bode, w))
        v.addWidget(self.canvas_bode)
        return w

    # ── Helper: slider ───────────────────────────────────────────
    def _slider(self, mn, mx, val):
        s = QSlider(Qt.Horizontal)
        s.setRange(mn, mx); s.setValue(val)
        s.setTickInterval((mx-mn)//10)
        return s

    # ── Callbacks ────────────────────────────────────────────────
    def _on_fizic(self, attr, val):
        setattr(self.motor, attr, val)
        self.motor._build()
        self.motor.proiecteaza()
        self._k_direct_mode = False
        self._update_all()

    def _on_zeta(self, v):
        self.motor.zeta = v / 100.0
        self.lbl_zeta.setText(f"{self.motor.zeta:.2f}")
        self.motor.proiecteaza()
        self._k_direct_mode = False
        self._sync_K_spins()
        self._update_all()

    def _on_wn(self, v):
        self.motor.wn = float(v)
        self.lbl_wn.setText(str(v))
        self.motor.proiecteaza()
        self._k_direct_mode = False
        self._sync_K_spins()
        self._update_all()

    def _on_K_direct(self, attr, val):
        if self._k_direct_mode:
            return
        self._k_direct_mode = True
        idx = {"k1":0,"k2":1,"k3":2}[attr]
        self.motor.K_fb[idx] = val
        self.motor.A_cl = self.motor.A - self.motor.B @ self.motor.K_fb.reshape(1,-1)
        try:
            dc_gain = self.motor.C @ np.linalg.solve(-self.motor.A_cl, self.motor.B)
            self.motor.Nr = 1.0 / float(dc_gain.item())
        except:
            self.motor.Nr = 1.0
        self.motor.poli_cl = eigvals(self.motor.A_cl)
        self._update_all()
        self._k_direct_mode = False

    def _sync_K_spins(self):
        self._k_direct_mode = True
        for i, attr in enumerate(["k1","k2","k3"]):
            self.spins_K[attr].setValue(float(self.motor.K_fb[i]))
        self._k_direct_mode = False

    def _reset(self):
        self.motor = MotorDC()
        self.motor.proiecteaza()
        # Reset spinuri fizice
        vals = {"J":3.2284e-6,"b":3.5077e-6,"K":0.0274,"R":4.0,"L":2.75e-6}
        for k,v in vals.items():
            self.spins_fizic[k].blockSignals(True)
            self.spins_fizic[k].setValue(v)
            self.spins_fizic[k].blockSignals(False)
        self.sl_zeta.setValue(60); self.sl_wn.setValue(300)
        self._k_direct_mode = False
        self._sync_K_spins()
        self._update_all()

    def _export(self):
        m = self.motor
        txt = (f"J={m.J:.4e}, b={m.b:.4e}, K={m.K:.4f}, R={m.R:.2f}, L={m.L:.4e}\n"
               f"zeta={m.zeta:.3f}, wn={m.wn:.1f}\n"
               f"K_fb=[{m.K_fb[0]:.6f}, {m.K_fb[1]:.6f}, {m.K_fb[2]:.6f}]\n"
               f"Nr={m.Nr:.6f}\n")
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.information(self, "Parametrii curenti", txt)

    # ── Actualizare completa ─────────────────────────────────────
    def _update_all(self):
        self._update_perf()
        idx = self.tabs.currentIndex()
        if idx == 0: self._plot_main()
        elif idx == 1: self._plot_states()
        elif idx == 2: self._plot_rlocus()
        elif idx == 3: self._plot_bode()
        # Deseneaza si tabul inactiv la urmatoarea selectie
        self.tabs.currentChanged.connect(self._on_tab)

    def _on_tab(self, idx):
        self.tabs.currentChanged.disconnect(self._on_tab)
        self._update_all()

    # ── Actualizare performante ──────────────────────────────────
    def _update_perf(self):
        m = self.motor
        try:
            t, y = m.step_cl()
            p    = m.performante(t, y)
        except:
            return

        def fmt(v, dec=4):
            return f"{v:.{dec}f}" if not np.isnan(v) else "N/A"

        self.lbl_perf["tr (0→90%) [s]:"].setText(fmt(p['tr']))
        self.lbl_perf["ts (±2%) [s]:"].setText(fmt(p['ts']))
        self.lbl_perf["OS [%]:"].setText(fmt(p['os'], 2))
        self.lbl_perf["Ess pozitie:"].setText(f"{p['ess']:.2e}")
        self.lbl_perf["Nr:"].setText(f"{m.Nr:.5f}")

        ok_style  = "background:#c8f0c8;color:#1a5c1a;border-radius:4px;padding:2px 6px;font-weight:bold"
        fail_style= "background:#f0c8c8;color:#5c1a1a;border-radius:4px;padding:2px 6px;font-weight:bold"

        def semafor(lbl_key, ok):
            lbl = self.lbl_ok[lbl_key]
            lbl.setText("OK" if ok else "FAIL")
            lbl.setStyleSheet(ok_style if ok else fail_style)

        semafor("tr < 0.04s:", p['tr'] < 0.04)
        semafor("OS < 16%:",   p['os'] < 16)
        semafor("Ess = 0:",    p['ess'] < 0.01)

        self._sync_K_spins()

    # ── Graficele ────────────────────────────────────────────────
    def _plot_main(self):
        m = self.motor
        for ax in [self.ax_ol, self.ax_cl]:
            ax.cla()

        # OL
        t_ol, y_ol = m.step_ol(t_end=0.25)
        self.ax_ol.plot(t_ol, y_ol, 'royalblue', lw=2)
        self.ax_ol.set_title("Circuit deschis — treapta unitara", fontweight='bold')
        self.ax_ol.set_xlabel("Timp [s]"); self.ax_ol.set_ylabel("θ(t) [rad]")
        self.ax_ol.annotate("Rampa divergenta\n(pol la s=0)",
                            xy=(0.15, y_ol[-1]*0.6), fontsize=9,
                            bbox=dict(boxstyle='round', fc='lightyellow', alpha=0.8))
        self.ax_ol.grid(True, alpha=0.4)

        # BCI
        t_cl, y_cl = m.step_cl()
        self.ax_cl.plot(t_cl, y_cl, 'crimson', lw=2.5, label='y(t) BCI')
        self.ax_cl.axhline(1,    color='k',      lw=1.2, ls='--', label='Ref = 1')
        self.ax_cl.axhline(1.16, color='green',  lw=1,   ls='--', label='OS 16%')
        self.ax_cl.axhline(0.98, color='purple', lw=0.8, ls=':')
        self.ax_cl.axhline(1.02, color='purple', lw=0.8, ls=':', label='±2%')
        self.ax_cl.axvline(0.04, color='navy',   lw=1.2, ls='--', label='tr=0.04s')
        self.ax_cl.set_xlim(0, 0.1); self.ax_cl.set_ylim(-0.05, 1.4)
        self.ax_cl.set_title("Bucla inchisa — reactie dupa stare", fontweight='bold')
        self.ax_cl.set_xlabel("Timp [s]"); self.ax_cl.set_ylabel("θ(t) [rad]")
        self.ax_cl.legend(fontsize=8, loc='lower right')
        self.ax_cl.grid(True, alpha=0.4)

        self.canvas_main.draw()

    def _plot_states(self):
        m = self.motor
        try:
            t, X = m.step_states()
        except:
            return
        titles = ["x₁ = θ (pozitie) [rad]", "x₂ = θ̇ (viteza) [rad/s]", "x₃ = i (curent) [A]"]
        colors = ['crimson', 'royalblue', 'seagreen']
        for i, ax in enumerate(self.ax_s):
            ax.cla()
            ax.plot(t, X[:,i], color=colors[i], lw=2)
            ax.axhline(0, color='k', lw=0.8, ls='--')
            if i == 0: ax.axhline(1, color='k', lw=1.2, ls='--')
            ax.set_title(titles[i], fontsize=9, fontweight='bold')
            ax.set_xlabel("Timp [s]"); ax.grid(True, alpha=0.4)
        self.fig_states.suptitle("Evolutia starilor sistemului in bucla inchisa",
                                  fontweight='bold', y=1.01)
        self.canvas_states.draw()

    def _plot_rlocus(self):
        m = self.motor
        self.ax_rl.cla()
        try:
            K_vals, roots = m.rlocus_approx()
            roots_r = roots.real; roots_i = roots.imag
            for col in range(3):
                self.ax_rl.plot(roots_r[:,col], roots_i[:,col],
                                'b.', ms=1.5, alpha=0.5)
            # Poli deschisi (x)
            p_ol = m.poli_ol()
            self.ax_rl.plot(p_ol.real, p_ol.imag, 'bx', ms=12, mew=2.5,
                            label='Poli OL')
            # Poli doriti
            pd = m._poli_doriti()
            self.ax_rl.plot(pd.real, pd.imag, 'r*', ms=14,
                            label='Poli doriti')
            # Poli BCI
            self.ax_rl.plot(m.poli_cl.real, m.poli_cl.imag, 'gs', ms=9,
                            label='Poli BCI')
            # Linii ghidaj
            th = np.arccos(m.zeta)
            r  = m.wn * 2.5
            for sign in [1,-1]:
                self.ax_rl.plot([0, -r*np.cos(th)],[0, sign*r*np.sin(th)],
                                'g--', lw=0.8, alpha=0.6)
            ang = np.linspace(0, 2*np.pi, 300)
            self.ax_rl.plot(m.wn*np.cos(ang), m.wn*np.sin(ang),
                            'g--', lw=0.8, alpha=0.5, label=f'ωn={m.wn:.0f}')
        except Exception as e:
            self.ax_rl.text(0.5, 0.5, f"Eroare: {e}", transform=self.ax_rl.transAxes, ha='center')

        self.ax_rl.axhline(0, color='k', lw=0.5)
        self.ax_rl.axvline(0, color='k', lw=0.5)
        self.ax_rl.set_xlabel("Re(s)"); self.ax_rl.set_ylabel("Im(s)")
        self.ax_rl.set_title("Locul radacinilor + plasarea polilor", fontweight='bold')
        self.ax_rl.legend(fontsize=8)
        self.ax_rl.set_xlim(-m.wn*4, m.wn*0.5)
        self.ax_rl.set_ylim(-m.wn*3, m.wn*3)
        self.ax_rl.grid(True, alpha=0.4)
        self.canvas_rl.draw()

    def _plot_bode(self):
        m = self.motor
        self.ax_bm.cla(); self.ax_bp.cla()
        try:
            w, mag, phase = m.bode()
            self.ax_bm.semilogx(w, mag, 'royalblue', lw=2)
            self.ax_bm.axhline(0,  color='k', lw=0.8, ls='--', label='0 dB')
            self.ax_bm.axhline(-3, color='r', lw=0.8, ls=':',  label='-3 dB')
            self.ax_bm.set_ylabel("Magnitudine [dB]")
            self.ax_bm.set_title("Diagrama Bode — Circuit deschis", fontweight='bold')
            self.ax_bm.legend(fontsize=8); self.ax_bm.grid(True, which='both', alpha=0.4)

            self.ax_bp.semilogx(w, phase, 'crimson', lw=2)
            self.ax_bp.axhline(-180, color='k', lw=0.8, ls='--', label='-180°')
            self.ax_bp.set_xlabel("Frecventa [rad/s]"); self.ax_bp.set_ylabel("Faza [°]")
            self.ax_bp.legend(fontsize=8); self.ax_bp.grid(True, which='both', alpha=0.4)
        except Exception as e:
            self.ax_bm.text(0.5, 0.5, f"Eroare: {e}", transform=self.ax_bm.transAxes)
        self.canvas_bode.draw()


# ═══════════════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # Paleta neutra/moderna - White mode
    pal = QPalette()
    pal.setColor(QPalette.Window,       QColor(255,255,255))
    pal.setColor(QPalette.WindowText,   QColor(0,0,0))
    pal.setColor(QPalette.Base,         QColor(255,255,255))
    pal.setColor(QPalette.AlternateBase,QColor(248,248,248))
    pal.setColor(QPalette.ToolTipBase,  QColor(255,255,255))
    pal.setColor(QPalette.ToolTipText,  QColor(0,0,0))
    pal.setColor(QPalette.Text,         QColor(0,0,0))
    pal.setColor(QPalette.Button,       QColor(240,240,240))
    pal.setColor(QPalette.ButtonText,   QColor(0,0,0))
    pal.setColor(QPalette.BrightText,   QColor(0,0,0))
    pal.setColor(QPalette.Link,         QColor(0,0,238))
    pal.setColor(QPalette.Highlight,    QColor(76,163,224))
    pal.setColor(QPalette.HighlightedText, QColor(255,255,255))
    pal.setColor(QPalette.Dark,         QColor(200,200,200))
    pal.setColor(QPalette.Shadow,       QColor(230,230,230))
    pal.setColor(QPalette.Light,        QColor(255,255,255))
    pal.setColor(QPalette.Midlight,     QColor(250,250,250))
    pal.setColor(QPalette.Mid,          QColor(220,220,220))
    app.setPalette(pal)

    win = MainWindow()
    win.show()
    sys.exit(app.exec_())