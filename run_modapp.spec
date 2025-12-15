# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files

# Inclure automatiquement les templates et statics de l'app 'eglise'
datas = [
    ('templates', 'templates'),
    ('eglise/templates', 'eglise/templates'),
    ('static', 'static'),
    ('eglise/static', 'eglise/static'),
]

a = Analysis(
    ['run_modapp.py'],
    pathex=[],
    binaries=[],
    datas=datas,  # <-- ici on inclut les datas
    hiddenimports=[],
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
    a.binaries,
    a.datas,
    [],
    name='run_modapp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # False pour GUI, True pour console
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
