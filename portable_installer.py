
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
                "AnujScan Pro installed successfully!

" +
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
            f.write(f"@echo off
")
            f.write(f"cd /d {os.getcwd()}
")
            f.write(f"python launch_gui.py
")
            f.write(f"pause
")
            
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    installer = AnujScanInstaller()
    installer.run()
