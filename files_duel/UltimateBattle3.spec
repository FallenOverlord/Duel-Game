# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['duel3.4.py'],
    pathex=['E:\\用户\\桌面\\王中意\\图书馆\\codes\\pygame\\duel'],  # Escape backslashes or use double backslashes
    binaries=[],
    datas=[
        ('E:\\用户\\桌面\\王中意\\图书馆\\codes\\pygame\\duel\\Assets', 'Assets'),  # Full path to the 'Assets' folder
        ('E:\\用户\\桌面\\王中意\\图书馆\\codes\\pygame\\duel\\files_duel', 'files_duel'),  # Full path to the 'files_duel' folder
    ],

    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='UltimateBattle3',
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
)
