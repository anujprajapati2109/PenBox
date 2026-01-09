#!/usr/bin/env python3
"""
AnujScan Pro - Executable Builder
Creates a standalone executable using PyInstaller
"""

import os
import sys
import subprocess
import shutil

def install_pyinstaller():
    """Install PyInstaller if not available"""
    try:
        import PyInstaller
        print("✅ PyInstaller already installed")
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

def create_main_entry():
    """Create main entry point for the executable"""
    main_content = '''
import sys
import os
from PyQt6.QtWidgets import QApplication, QMessageBox

def main():
    try:
        # Add current directory to path
        if hasattr(sys, '_MEIPASS'):
            # Running as PyInstaller bundle
            os.chdir(sys._MEIPASS)
        
        from anujscan.gui import launch_gui
        launch_gui()
    except ImportError as e:
        app = QApplication(sys.argv)
        QMessageBox.critical(None, "Error", f"Missing dependencies: {e}")
        sys.exit(1)
    except Exception as e:
        app = QApplication(sys.argv)
        QMessageBox.critical(None, "Error", f"Application error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
'''
    
    with open('anujscan_main.py', 'w') as f:
        f.write(main_content)
    print("✅ Created main entry point")

def build_executable():
    """Build the executable using PyInstaller"""
    print("🔨 Building executable...")
    
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=AnujScanPro",
        "--icon=icon.ico" if os.path.exists("icon.ico") else "",
        "--add-data=anujscan;anujscan",
        "--hidden-import=PyQt6",
        "--hidden-import=requests",
        "--hidden-import=socket",
        "--hidden-import=json",
        "--hidden-import=threading",
        "--hidden-import=concurrent.futures",
        "anujscan_main.py"
    ]
    
    # Remove empty icon parameter if no icon exists
    cmd = [arg for arg in cmd if arg]
    
    try:
        subprocess.check_call(cmd)
        print("✅ Executable built successfully!")
        print("📁 Check the 'dist' folder for AnujScanPro.exe")
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    
    return True

def create_installer():
    """Create NSIS installer script"""
    nsis_script = '''
!define APP_NAME "AnujScan Pro"
!define APP_VERSION "2.0"
!define APP_PUBLISHER "Anuj Prajapati"
!define APP_EXE "AnujScanPro.exe"

Name "${APP_NAME}"
OutFile "AnujScanPro_Installer.exe"
InstallDir "$PROGRAMFILES\\${APP_NAME}"
RequestExecutionLevel admin

Page directory
Page instfiles

Section "Install"
    SetOutPath "$INSTDIR"
    File "dist\\${APP_EXE}"
    
    ; Create desktop shortcut
    CreateShortCut "$DESKTOP\\${APP_NAME}.lnk" "$INSTDIR\\${APP_EXE}"
    
    ; Create start menu shortcut
    CreateDirectory "$SMPROGRAMS\\${APP_NAME}"
    CreateShortCut "$SMPROGRAMS\\${APP_NAME}\\${APP_NAME}.lnk" "$INSTDIR\\${APP_EXE}"
    CreateShortCut "$SMPROGRAMS\\${APP_NAME}\\Uninstall.lnk" "$INSTDIR\\uninstall.exe"
    
    ; Create uninstaller
    WriteUninstaller "$INSTDIR\\uninstall.exe"
    
    ; Add to Add/Remove Programs
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayName" "${APP_NAME}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "UninstallString" "$INSTDIR\\uninstall.exe"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "Publisher" "${APP_PUBLISHER}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
SectionEnd

Section "Uninstall"
    Delete "$INSTDIR\\${APP_EXE}"
    Delete "$INSTDIR\\uninstall.exe"
    Delete "$DESKTOP\\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\\${APP_NAME}\\${APP_NAME}.lnk"
    Delete "$SMPROGRAMS\\${APP_NAME}\\Uninstall.lnk"
    RMDir "$SMPROGRAMS\\${APP_NAME}"
    RMDir "$INSTDIR"
    
    DeleteRegKey HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APP_NAME}"
SectionEnd
'''
    
    with open('installer.nsi', 'w') as f:
        f.write(nsis_script)
    print("✅ Created NSIS installer script")

def main():
    print("🚀 AnujScan Pro - Executable Builder")
    print("=" * 40)
    
    # Install PyInstaller
    install_pyinstaller()
    
    # Create main entry point
    create_main_entry()
    
    # Build executable
    if build_executable():
        print("\n🎉 Build completed successfully!")
        print("📁 Executable location: dist/AnujScanPro.exe")
        
        # Create installer script
        create_installer()
        print("📝 NSIS installer script created: installer.nsi")
        print("\n📋 Next steps:")
        print("1. Install NSIS (Nullsoft Scriptable Install System)")
        print("2. Right-click installer.nsi and select 'Compile NSIS Script'")
        print("3. This will create AnujScanPro_Installer.exe")
    else:
        print("❌ Build failed!")

if __name__ == "__main__":
    main()