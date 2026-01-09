@echo off
title AnujScan Pro - Installer Builder
echo.
echo ========================================
echo    AnujScan Pro - Installer Builder
echo ========================================
echo.

echo 1. Installing build dependencies...
pip install pyinstaller auto-py-to-exe --quiet

echo 2. Creating portable version...
python create_portable.py

echo 3. Building standalone executable...
python build_exe.py

echo.
echo ========================================
echo Build completed!
echo ========================================
echo.
echo Available distributions:
echo 1. AnujScanPro_Portable.zip - Portable version
echo 2. dist/AnujScanPro.exe - Standalone executable
echo 3. installer.nsi - NSIS installer script
echo.
echo To create Windows installer:
echo 1. Install NSIS from https://nsis.sourceforge.io/
echo 2. Right-click installer.nsi and select "Compile NSIS Script"
echo.
pause