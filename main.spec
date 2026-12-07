
# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

project_dir = Path(SPECPATH)
asset_extensions = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".mp3", ".wav"}
datas = [
    (str(p), ".")
    for p in project_dir.iterdir()
    if p.is_file() and p.suffix.lower() in asset_extensions
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
	datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
	runtime_hooks=["set_bundle_cwd.py"],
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
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['ds.ico'],
)
