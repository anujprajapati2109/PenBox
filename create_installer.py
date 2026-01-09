#!/usr/bin/env python3
"""
AnujScan Pro - Professional Installer Creator
Creates a complete installer with modern UI using Inno Setup
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil

def download_inno_setup():
    """Download and extract Inno Setup compiler"""
    print("📥 Downloading Inno Setup compiler...")
    
    inno_url = "https://jrsoftware.org/download.php/is.exe"
    inno_file = "innosetup.exe"
    
    try:
        urllib.request.urlretrieve(inno_url, inno_file)
        print("✅ Inno Setup downloaded")
        
        print("🔧 Please install Inno Setup manually:")
        print(f"   1. Run {inno_file}")
        print("   2. Follow installation wizard")
        print("   3. Run this script again")
        
        # Try to run installer
        os.startfile(inno_file)
        return False
        
    except Exception as e:
        print(f"❌ Download failed: {e}")
        print("💡 Please download Inno Setup manually from: https://jrsoftware.org/isinfo.php")
        return False

def create_icon():
    """Create a simple icon file"""
    # Create a simple ICO file (placeholder)
    ico_content = b'\x00\x00\x01\x00\x01\x00\x10\x10\x00\x00\x01\x00\x08\x00h\x05\x00\x00\x16\x00\x00\x00(\x00\x00\x00\x10\x00\x00\x00 \x00\x00\x00\x01\x00\x08\x00\x00\x00\x00\x00@\x05\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00'
    
    try:
        with open('icon.ico', 'wb') as f:
            f.write(ico_content + b'\x00' * (1400 - len(ico_content)))  # Pad to make valid ICO
        print("✅ Created icon file")
    except:
        print("⚠️  Could not create icon file")

def create_license():
    """Create license file"""
    license_content = """MIT License

Copyright (c) 2024 Anuj Prajapati

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    
    with open('LICENSE', 'w') as f:
        f.write(license_content)
    print("✅ Created LICENSE file")

def find_inno_setup():
    """Find Inno Setup compiler"""
    possible_paths = [
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
        r"C:\Program Files\Inno Setup 6\ISCC.exe",
        r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        r"C:\Program Files\Inno Setup 5\ISCC.exe"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

def build_installer():
    """Build the installer using Inno Setup"""
    print("🔨 Building installer...")
    
    # Find Inno Setup compiler
    iscc_path = find_inno_setup()
    
    if not iscc_path:
        print("❌ Inno Setup not found!")
        if download_inno_setup():
            iscc_path = find_inno_setup()
        else:
            return False
    
    if not iscc_path:
        print("❌ Please install Inno Setup and try again")
        return False
    
    print(f"✅ Found Inno Setup: {iscc_path}")
    
    # Create output directory
    os.makedirs("installer_output", exist_ok=True)
    
    try:
        # Compile installer
        result = subprocess.run([iscc_path, "installer_script.iss"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Installer built successfully!")
            print("📁 Location: installer_output/AnujScanPro_Setup.exe")
            return True
        else:
            print(f"❌ Build failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Build error: {e}")
        return False

def create_portable_installer():
    """Create a portable Python installer"""
    print("📦 Creating portable installer...")
    
    portable_script = '''
import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox, ttk
import threading
import urllib.request

class AnujScanInstaller:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AnujScan Pro - Installer")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#2c3e50", height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        title = tk.Label(header, text="AnujScan Pro", 
                        font=("Arial", 20, "bold"), 
                        fg="white", bg="#2c3e50")
        title.pack(pady=20)
        
        # Main content
        main = tk.Frame(self.root, bg="white")
        main.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Welcome text
        welcome = tk.Label(main, text="Welcome to AnujScan Pro Setup", 
                          font=("Arial", 14, "bold"), bg="white")
        welcome.pack(pady=10)
        
        desc = tk.Label(main, text="Advanced Security Scanner & Penetration Testing Tool", 
                       font=("Arial", 10), bg="white", fg="gray")
        desc.pack()
        
        # Progress
        self.progress = ttk.Progressbar(main, mode='indeterminate')
        self.progress.pack(pady=20, fill="x")
        
        # Status
        self.status = tk.Label(main, text="Ready to install", 
                              font=("Arial", 10), bg="white")
        self.status.pack(pady=5)
        
        # Buttons
        btn_frame = tk.Frame(main, bg="white")
        btn_frame.pack(pady=20)
        
        self.install_btn = tk.Button(btn_frame, text="Install AnujScan Pro", 
                                   command=self.start_install,
                                   bg="#3498db", fg="white", 
                                   font=("Arial", 12, "bold"),
                                   padx=20, pady=10)
        self.install_btn.pack(side="left", padx=10)
        
        self.cancel_btn = tk.Button(btn_frame, text="Cancel", 
                                  command=self.root.quit,
                                  bg="#e74c3c", fg="white",
                                  font=("Arial", 12),
                                  padx=20, pady=10)
        self.cancel_btn.pack(side="left", padx=10)
        
    def update_status(self, text):
        self.status.config(text=text)
        self.root.update()
        
    def start_install(self):
        self.install_btn.config(state="disabled")
        self.progress.start()
        
        # Run installation in thread
        thread = threading.Thread(target=self.install)
        thread.daemon = True
        thread.start()
        
    def install(self):
        try:
            # Check Python
            self.update_status("Checking Python installation...")
            result = subprocess.run(["python", "--version"], 
                                  capture_output=True, text=True)
            
            if result.returncode != 0:
                messagebox.showerror("Error", 
                    "Python not found! Please install Python 3.8+ from python.org")
                return
                
            # Install dependencies
            self.update_status("Installing dependencies...")
            subprocess.run(["pip", "install", "-r", "requirements.txt"], 
                          check=True, capture_output=True)
            
            # Create shortcuts
            self.update_status("Creating shortcuts...")
            self.create_shortcuts()
            
            self.progress.stop()
            self.update_status("Installation completed successfully!")
            
            messagebox.showinfo("Success", 
                "AnujScan Pro installed successfully!\n\n" +
                "You can now run it from Desktop or Start Menu.")
            
            self.root.quit()
            
        except Exception as e:
            self.progress.stop()
            self.update_status("Installation failed!")
            messagebox.showerror("Error", f"Installation failed: {str(e)}")
            
    def create_shortcuts(self):
        # Create desktop shortcut (simplified)
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        shortcut_path = os.path.join(desktop, "AnujScan Pro.bat")
        
        with open(shortcut_path, "w") as f:
            f.write(f"@echo off\n")
            f.write(f"cd /d {os.getcwd()}\n")
            f.write(f"python launch_gui.py\n")
            f.write(f"pause\n")
            
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    installer = AnujScanInstaller()
    installer.run()
'''
    
    with open('portable_installer.py', 'w', encoding='utf-8') as f:
        f.write(portable_script)
    
    print("✅ Created portable installer")

def main():
    print("🚀 AnujScan Pro - Professional Installer Creator")
    print("=" * 50)
    
    # Create necessary files
    create_icon()
    create_license()
    create_portable_installer()
    
    print("\n📋 Choose installer type:")
    print("1. Professional Installer (Inno Setup) - Recommended")
    print("2. Portable Python Installer (Tkinter GUI)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        if build_installer():
            print("\n🎉 Professional installer created!")
            print("📁 File: installer_output/AnujScanPro_Setup.exe")
            print("📤 This file can be shared and will install AnujScan Pro on any Windows PC")
        else:
            print("\n❌ Professional installer creation failed")
            print("💡 Falling back to portable installer...")
            choice = "2"
    
    if choice == "2":
        print("\n📦 Portable installer created!")
        print("📁 File: portable_installer.py")
        print("📤 Run this file on target PC to install AnujScan Pro")
        
        # Create batch launcher for portable installer
        with open('AnujScanPro_Installer.bat', 'w') as f:
            f.write('@echo off\n')
            f.write('title AnujScan Pro - Installer\n')
            f.write('python portable_installer.py\n')
            f.write('pause\n')
        
        print("📁 Batch launcher: AnujScanPro_Installer.bat")
    
    print("\n✅ Installer creation completed!")

if __name__ == "__main__":
    main()