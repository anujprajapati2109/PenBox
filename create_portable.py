#!/usr/bin/env python3
"""
AnujScan Pro - Portable Version Creator
Creates a portable version that can run on any Windows computer
"""

import os
import sys
import subprocess
import zipfile
import shutil

def create_portable_launcher():
    """Create a batch file launcher for portable version"""
    launcher_content = '''@echo off
title AnujScan Pro - Portable Security Scanner
echo.
echo ========================================
echo    AnujScan Pro - Portable Version
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

REM Install required packages
echo Installing required packages...
pip install -r requirements.txt --quiet

REM Launch the application
echo Starting AnujScan Pro...
python launch_gui.py

pause
'''
    
    with open('AnujScanPro_Portable.bat', 'w') as f:
        f.write(launcher_content)
    print("✅ Created portable launcher")

def create_readme():
    """Create README for portable version"""
    readme_content = '''# AnujScan Pro - Portable Version

## 🚀 Quick Start

1. **Double-click** `AnujScanPro_Portable.bat` to run
2. The first run will install required packages automatically
3. AnujScan Pro GUI will launch

## 📋 Requirements

- Windows 7/8/10/11
- Python 3.8 or higher
- Internet connection (for first-time setup)

## 🔧 Manual Installation

If the automatic installer doesn't work:

```bash
pip install -r requirements.txt
python launch_gui.py
```

## 🛡️ Features

- 🔍 Subdomain Scanner (1000+ wordlist)
- 🌐 WHOIS Lookup with Geolocation
- 🚪 Advanced Port Scanner
- 🔒 SSL Certificate Analyzer
- 📊 HTTP Headers Security Analysis
- 📁 Directory Brute-Forcer

## 📞 Support

Created by Anuj Prajapati
GitHub: https://github.com/anuj/anujscan-pro

## 🔒 Security Note

This tool is for educational and authorized testing only.
Always get permission before scanning networks you don't own.
'''
    
    with open('README_PORTABLE.md', 'w') as f:
        f.write(readme_content)
    print("✅ Created portable README")

def create_portable_zip():
    """Create portable ZIP package"""
    print("📦 Creating portable ZIP package...")
    
    # Files to include in portable version
    files_to_include = [
        'anujscan/',
        'launch_gui.py',
        'requirements.txt',
        'AnujScanPro_Portable.bat',
        'README_PORTABLE.md',
        'LICENSE'
    ]
    
    with zipfile.ZipFile('AnujScanPro_Portable.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        for item in files_to_include:
            if os.path.exists(item):
                if os.path.isdir(item):
                    # Add directory recursively
                    for root, dirs, files in os.walk(item):
                        for file in files:
                            file_path = os.path.join(root, file)
                            arcname = file_path.replace('\\', '/')
                            zipf.write(file_path, arcname)
                else:
                    # Add single file
                    zipf.write(item, item)
            else:
                print(f"⚠️  Warning: {item} not found, skipping...")
    
    print("✅ Portable ZIP created: AnujScanPro_Portable.zip")

def build_standalone_exe():
    """Build standalone EXE using auto-py-to-exe"""
    print("🔨 Building standalone EXE...")
    
    try:
        # Install auto-py-to-exe if not available
        subprocess.check_call([sys.executable, "-m", "pip", "install", "auto-py-to-exe", "--quiet"])
        
        # Create spec file for PyInstaller
        spec_content = '''
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['launch_gui.py'],
    pathex=[],
    binaries=[],
    datas=[('anujscan', 'anujscan')],
    hiddenimports=['PyQt6', 'requests', 'socket', 'json', 'threading', 'concurrent.futures'],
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
    name='AnujScanPro',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
'''
        
        with open('AnujScanPro.spec', 'w') as f:
            f.write(spec_content)
        
        # Build with PyInstaller
        subprocess.check_call([sys.executable, "-m", "PyInstaller", "AnujScanPro.spec", "--clean"])
        
        print("✅ Standalone EXE built successfully!")
        print("📁 Location: dist/AnujScanPro.exe")
        
    except Exception as e:
        print(f"❌ EXE build failed: {e}")
        print("💡 Try running: pip install pyinstaller")

def main():
    print("🚀 AnujScan Pro - Portable Version Creator")
    print("=" * 45)
    
    # Create portable launcher
    create_portable_launcher()
    
    # Create README
    create_readme()
    
    # Create portable ZIP
    create_portable_zip()
    
    print("\n🎉 Portable version created successfully!")
    print("\n📦 Available packages:")
    print("1. AnujScanPro_Portable.zip - Requires Python on target machine")
    
    # Ask if user wants standalone EXE
    choice = input("\n❓ Create standalone EXE? (y/n): ").lower().strip()
    if choice == 'y':
        build_standalone_exe()
        print("2. dist/AnujScanPro.exe - Standalone executable")
    
    print("\n✅ All done! Your portable AnujScan Pro is ready!")

if __name__ == "__main__":
    main()