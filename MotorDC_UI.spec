# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['motor_dc_ui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['scipy', 'scipy.linalg', 'scipy.signal', 'numpy', 'matplotlib', 'matplotlib.backends.backend_qt5agg', 'matplotlib.figure', 'PyQt5.QtCore', 'PyQt5.QtGui', 'PyQt5.QtWidgets'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='MotorDC_UI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['None'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='MotorDC_UI',
)
app = BUNDLE(
    coll,
    name='MotorDC_UI.app',
    icon='None',
    bundle_identifier=None,
)
